#!/usr/bin/env python3
"""Scrape Learn Ruby the Hard Way (free HTML edition) into Markdown files.

The script reads the table of contents from the book index, downloads every
chapter, converts the HTML content to Markdown and stores one file per page.
Internal links are rewritten from ``*.html`` to ``*.md``. Images are downloaded
to ``public/images/book`` (configurable) and referenced from the Markdown.

Usage (from the project root):

    python3 scripts/scrape.py
    python3 scripts/scrape.py --out src/content/book --no-images
"""

from __future__ import annotations

import argparse
import json
import posixpath
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

try:
    from bs4 import BeautifulSoup, Comment, NavigableString, Tag
except ImportError:  # pragma: no cover - helpful message for missing dependency
    sys.exit("Missing dependency: install beautifulsoup4 (pip install beautifulsoup4)")

DEFAULT_BASE_URL = "http://learnrubythehardway.org/book/"
PROJECT_ROOT = Path(__file__).resolve().parent.parent
USER_AGENT = (
    "Mozilla/5.0 (compatible; learn-ruby-hard-way-scraper/1.0; "
    "+https://github.com/)"
)

BLOCK_TAGS = {
    "address",
    "article",
    "aside",
    "blockquote",
    "div",
    "dl",
    "fieldset",
    "figcaption",
    "figure",
    "footer",
    "form",
    "h1",
    "h2",
    "h3",
    "h4",
    "h5",
    "h6",
    "header",
    "hr",
    "main",
    "nav",
    "ol",
    "p",
    "pre",
    "section",
    "table",
    "ul",
}


def fetch_bytes(url: str, retries: int = 3, timeout: int = 30) -> bytes:
    """Fetch a URL with a few retries and a simple backoff."""
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = exc
            if attempt < retries:
                time.sleep(attempt * 1.5)
    raise RuntimeError(f"Could not fetch {url}: {last_error}")


def fetch_text(url: str, retries: int = 3, timeout: int = 30) -> str:
    data = fetch_bytes(url, retries=retries, timeout=timeout)
    return data.decode("utf-8", errors="replace")


def _is_book_host(netloc: str, base_netloc: str) -> bool:
    return netloc == base_netloc or netloc in (
        "learnrubythehardway.org",
        "www.learnrubythehardway.org",
    )


def _book_relative_path(url: str, base_url: str) -> str | None:
    parsed = urllib.parse.urlparse(url)
    base = urllib.parse.urlparse(base_url)
    if not _is_book_host(parsed.netloc, base.netloc):
        return None
    if not parsed.path.startswith(base.path):
        return None
    return parsed.path[len(base.path) :]


def discover_page_links(content: Tag, page_url: str, base_url: str) -> list[str]:
    """Return local book page paths linked from a content element."""
    base_path = urllib.parse.urlparse(base_url).path
    pages: list[str] = []
    seen: set[str] = set()

    for anchor in content.find_all("a", href=True):
        href = anchor["href"].strip()
        if not href or href.startswith("#"):
            continue
        resolved = urllib.parse.urljoin(page_url, href)
        relative = _book_relative_path(resolved, base_url)
        if relative is None or not relative.endswith(".html"):
            continue
        if not urllib.parse.urlparse(resolved).path.startswith(base_path):
            continue
        if relative in seen:
            continue
        seen.add(relative)
        pages.append(relative)

    return pages


def discover_pages(index_html: str, base_url: str) -> list[str]:
    """Return the chapter paths in table-of-contents order."""
    soup = BeautifulSoup(index_html, "html.parser")
    content = soup.select_one("div.content") or soup
    return discover_page_links(content, base_url, base_url)


def rewrite_link(href: str, base_url: str, current_url: str) -> str:
    """Turn links to book pages into relative local Markdown links."""
    href = href.strip()
    if not href or href.startswith("#"):
        return href

    parsed_href = urllib.parse.urlparse(href)
    if parsed_href.scheme and parsed_href.scheme not in ("http", "https"):
        return href

    resolved = urllib.parse.urljoin(current_url, href)
    parsed = urllib.parse.urlparse(resolved)
    fragment = f"#{parsed.fragment}" if parsed.fragment else ""
    relative = _book_relative_path(resolved, base_url)

    if relative is None:
        return resolved

    if relative in ("", "/"):
        target = "index.md"
    elif relative.endswith(".html"):
        target = relative[:-5] + ".md"
    else:
        return resolved

    current_relative = _book_relative_path(current_url, base_url) or ""
    current_dir = posixpath.dirname(current_relative)
    link = posixpath.relpath(target, current_dir or ".")
    return f"{link}{fragment}"


def output_name_for(relative: str) -> str:
    if relative in ("", "/"):
        return "index.md"
    if relative.endswith(".html"):
        return relative[:-5] + ".md"
    return relative


class ImageDownloader:
    def __init__(
        self,
        base_url: str,
        images_dir: Path,
        images_url: str,
        enabled: bool = True,
    ) -> None:
        self.base_url = base_url
        self.images_dir = images_dir
        self.images_url = images_url.rstrip("/")
        self.enabled = enabled
        self.cache: dict[str, str] = {}
        self.base_parsed = urllib.parse.urlparse(base_url)

    def resolve(self, src: str, page_url: str | None = None) -> str:
        src = src.strip()
        if not src:
            return src
        cache_key = f"{page_url or self.base_url}\n{src}"
        if cache_key in self.cache:
            return self.cache[cache_key]
        if src.startswith("data:"):
            return src

        absolute = urllib.parse.urljoin(page_url or self.base_url, src)
        if not self.enabled:
            self.cache[cache_key] = absolute
            return absolute

        parsed = urllib.parse.urlparse(absolute)
        if parsed.netloc != self.base_parsed.netloc or not parsed.path.startswith(
            "/book/"
        ):
            self.cache[cache_key] = absolute
            return absolute

        relative = parsed.path[len("/book/") :]
        if relative.startswith("_static/"):
            relative = relative[len("_static/") :]

        parts = [part for part in posixpath.normpath(relative).split("/") if part]
        if not parts or any(part in (".", "..") for part in parts):
            self.cache[cache_key] = absolute
            return absolute

        local_path = self.images_dir.joinpath(*parts)
        if not local_path.exists():
            local_path.parent.mkdir(parents=True, exist_ok=True)
            try:
                local_path.write_bytes(fetch_bytes(absolute))
            except Exception as exc:  # keep going even if an image fails
                print(f"  warning: could not download image {absolute}: {exc}")
                self.cache[cache_key] = absolute
                return absolute

        result = f"{self.images_url}/{posixpath.join(*parts)}"
        self.cache[cache_key] = result
        return result


class MarkdownConverter:
    def __init__(self, base_url: str, image_resolver) -> None:
        self.base_url = base_url
        self.current_url = base_url
        self.image_resolver = image_resolver

    # ------------------------------------------------------------------ public
    def convert(self, content: Tag, page_url: str) -> str:
        self.current_url = page_url
        blocks = self._blocks(content, section_depth=0)
        cleaned = [block.strip("\n") for block in blocks if block and block.strip()]
        return "\n\n".join(cleaned).strip() + "\n"

    # ------------------------------------------------------------------ blocks
    def _blocks(self, node: Tag, section_depth: int) -> list[str]:
        output: list[str] = []
        pending_inline: list = []

        def flush_inline() -> None:
            if not pending_inline:
                return
            text = self._inline_nodes(pending_inline).strip()
            pending_inline.clear()
            if text:
                output.append(text)

        for child in node.children:
            if isinstance(child, NavigableString):
                if isinstance(child, Comment):
                    continue
                pending_inline.append(child)
                continue
            if not isinstance(child, Tag):
                continue

            name = child.name
            if name in ("script", "style", "noscript"):
                continue

            if name in ("ul", "ol"):
                flush_inline()
                output.append(self._list(child, section_depth))
                continue

            if name in BLOCK_TAGS:
                flush_inline()
                result = self._block(child, section_depth)
                if result:
                    output.extend(result)
                continue

            pending_inline.append(child)

        flush_inline()
        return output

    def _block(self, tag: Tag, section_depth: int) -> list[str]:
        name = tag.name

        if name == "div":
            classes = tag.get("class", [])
            if "section" in classes:
                return self._blocks(tag, section_depth + 1)
            if "admonition" in classes:
                return [self._admonition(tag, section_depth)]
            return self._blocks(tag, section_depth)

        if name == "section":
            return self._blocks(tag, section_depth)

        if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = min(6, section_depth + 1)
            text = self._inline_children(tag).strip()
            return [f"{'#' * level} {text}"] if text else []

        if name == "p":
            if "admonition-title" in tag.get("class", []):
                return []
            text = self._inline_children(tag).strip()
            return [text] if text else []

        if name == "pre":
            return [self._code_block(tag)]

        if name == "table":
            if "highlighttable" in tag.get("class", []):
                pre = tag.select_one("td.code pre") or tag.select_one("pre")
                return [self._code_block(pre)] if pre else []
            return [self._table(tag)]

        if name == "blockquote":
            inner = "\n\n".join(self._blocks(tag, section_depth))
            return [self._quote(inner)] if inner.strip() else []

        if name == "dl":
            return self._definition_list(tag, section_depth)

        if name == "hr":
            return ["---"]

        if name in ("figure", "figcaption"):
            return self._blocks(tag, section_depth)

        return self._blocks(tag, section_depth)

    # ------------------------------------------------------------------- lists
    def _list(self, node: Tag, section_depth: int, indent: str = "") -> str:
        ordered = node.name == "ol"
        start_raw = node.get("start", "1")
        try:
            index = int(start_raw)
        except (TypeError, ValueError):
            index = 1

        lines: list[str] = []

        for item in node.find_all("li", recursive=False):
            marker = f"{index}. " if ordered else "- "
            if ordered:
                index += 1
            continuation = indent + " " * len(marker)
            parts: list[tuple[str, object]] = []
            pending: list = []

            def flush_pending() -> None:
                if not pending:
                    return
                text = self._inline_nodes(pending).strip()
                pending.clear()
                if text:
                    parts.append(("text", text))

            for child in item.children:
                if isinstance(child, NavigableString):
                    if isinstance(child, Comment):
                        continue
                    pending.append(child)
                    continue
                if not isinstance(child, Tag):
                    continue
                if child.name in ("ul", "ol"):
                    flush_pending()
                    parts.append(("nested", self._list(child, section_depth)))
                elif child.name == "p":
                    flush_pending()
                    text = self._inline_children(child).strip()
                    if text:
                        parts.append(("text", text))
                elif child.name in BLOCK_TAGS:
                    flush_pending()
                    for block in self._block(child, section_depth):
                        parts.append(("block", block))
                else:
                    pending.append(child)
            flush_pending()

            if not parts:
                lines.append((indent + marker).rstrip())
                continue

            first = True
            for kind, value in parts:
                if kind == "nested":
                    nested_lines = str(value).splitlines()
                    for nested_line in nested_lines:
                        if nested_line.strip():
                            lines.append(continuation + nested_line)
                        else:
                            lines.append("")
                    continue

                text = str(value)
                text_lines = text.split("\n")
                if first:
                    lines.append((indent + marker + text_lines[0]).rstrip())
                    first = False
                    for extra in text_lines[1:]:
                        lines.append((continuation + extra).rstrip())
                else:
                    lines.append("")
                    for extra in text_lines:
                        lines.append(
                            (continuation + extra).rstrip() if extra else ""
                        )

        return "\n".join(lines)

    # ----------------------------------------------------------- other blocks
    def _definition_list(self, node: Tag, section_depth: int) -> list[str]:
        output: list[str] = []
        for child in node.children:
            if not isinstance(child, Tag):
                continue
            if child.name == "dt":
                term = self._inline_children(child).strip()
                if term:
                    output.append(f"**{term}**")
            elif child.name == "dd":
                output.extend(self._blocks(child, section_depth))
        return output

    def _admonition(self, node: Tag, section_depth: int) -> str:
        title_el = node.find(class_=re.compile(r"admonition-title"))
        title = title_el.get_text(" ", strip=True) if title_el else "Note"
        if title_el is not None:
            title_el.extract()
        inner = "\n\n".join(self._blocks(node, section_depth))
        body = f"**{title}**"
        if inner.strip():
            body += f"\n\n{inner}"
        return self._quote(body)

    @staticmethod
    def _quote(text: str) -> str:
        lines = []
        for line in text.split("\n"):
            lines.append(f"> {line}".rstrip() if line else ">")
        return "\n".join(lines)

    # ------------------------------------------------------------------ tables
    def _table(self, table: Tag) -> str:
        rows: list[list[str]] = []
        header_has_th = False

        for tr in table.find_all("tr"):
            cells = tr.find_all(["th", "td"], recursive=False)
            if not cells:
                continue
            if any(cell.name == "th" for cell in cells):
                header_has_th = True
            rows.append([self._table_cell(cell) for cell in cells])

        if not rows:
            return ""

        width = max(len(row) for row in rows)
        rows = [row + [""] * (width - len(row)) for row in rows]

        if header_has_th:
            header = rows[0]
            body = rows[1:]
        else:
            header = rows[0]
            body = rows[1:]

        lines = [
            "| " + " | ".join(header) + " |",
            "| " + " | ".join(["---"] * width) + " |",
        ]
        for row in body:
            lines.append("| " + " | ".join(row) + " |")
        return "\n".join(lines)

    def _table_cell(self, cell: Tag) -> str:
        text = self._inline_children(cell).strip()
        text = text.replace("\n", "<br>")
        return text.replace("|", r"\|")

    # ------------------------------------------------------------------- code
    def _code_block(self, pre: Tag, language: str = "") -> str:
        text = pre.get_text()
        text = text.replace("\r\n", "\n").replace("\r", "\n").strip("\n")
        if not language:
            parent = pre.parent
            if pre.find("span", class_=["go", "gp"]):
                language = "console"
            elif "console" in pre.get("class", []):
                language = "console"
            elif (
                "highlight" in pre.get("class", [])
                or (isinstance(parent, Tag) and "highlight" in parent.get("class", []))
                or (isinstance(parent, Tag) and "code" in parent.get("class", []))
            ):
                language = "ruby"
        fence = "```"
        while fence in text:
            fence += "`"
        return f"{fence}{language}\n{text}\n{fence}"

    # ----------------------------------------------------------------- inline
    def _inline_children(self, node: Tag) -> str:
        return self._inline_nodes(list(node.children))

    def _inline_nodes(self, nodes: list) -> str:
        return "".join(self._inline_node(node) for node in nodes)

    def _inline_node(self, node) -> str:
        if isinstance(node, Comment):
            return ""
        if isinstance(node, NavigableString):
            return re.sub(r"\s+", " ", str(node))
        if not isinstance(node, Tag):
            return ""

        name = node.name
        if name in ("script", "style", "noscript"):
            return ""
        if name in ("tt", "code", "kbd", "samp"):
            return self._code_span(node.get_text())
        if name in ("em", "i"):
            inner = self._inline_children(node).strip()
            return f"*{inner}*" if inner else ""
        if name in ("strong", "b"):
            inner = self._inline_children(node).strip()
            return f"**{inner}**" if inner else ""
        if name == "a":
            inner = self._inline_children(node).strip()
            href = (node.get("href") or "").strip()
            if not href:
                return inner
            href = rewrite_link(href, self.base_url, self.current_url)
            if not inner:
                inner = href
            return f"[{inner}]({href})"
        if name == "img":
            src = node.get("src") or ""
            alt = (node.get("alt") or "").strip().replace("]", r"\]")
            if not src:
                return ""
            resolved = self.image_resolver(src, self.current_url)
            return f"![{alt}]({resolved})"
        if name == "br":
            return "  \n"
        if name in ("sup", "sub"):
            inner = self._inline_children(node).strip()
            return f"<{name}>{inner}</{name}>" if inner else ""
        if name in ("p", "div"):
            return self._inline_children(node).strip()
        return self._inline_children(node)

    @staticmethod
    def _code_span(text: str) -> str:
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            return ""
        ticks = "`"
        while ticks in text:
            ticks += "`"
        pad = " " if (text.startswith("`") or text.endswith("`")) else ""
        if text.startswith(" ") and text.endswith(" "):
            pad = " "
        return f"{ticks}{pad}{text}{pad}{ticks}"


def extract_content(html: str) -> tuple[Tag, str]:
    soup = BeautifulSoup(html, "html.parser")
    content = soup.select_one("div.content")
    if content is None:
        raise ValueError("page has no div.content")

    for comment in content.find_all(string=lambda value: isinstance(value, Comment)):
        comment.extract()

    title_el = content.find("h1", class_="title") or content.find("h1")
    if title_el is not None:
        title = title_el.get_text(" ", strip=True)
    else:
        title = "Learn Ruby the Hard Way"
    return content, title


def build_frontmatter(title: str, source: str, order: int) -> str:
    return (
        "---\n"
        f"title: {json.dumps(title, ensure_ascii=False)}\n"
        f"source: {json.dumps(source, ensure_ascii=False)}\n"
        f"order: {order}\n"
        "---\n\n"
    )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scrape Learn Ruby the Hard Way into Markdown files."
    )
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help=f"URL of the book index (default: {DEFAULT_BASE_URL})",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=PROJECT_ROOT / "content" / "book-en",
        help="Directory for the generated Markdown files (default: content/book-en)",
    )
    parser.add_argument(
        "--images-dir",
        type=Path,
        default=PROJECT_ROOT / "public" / "images" / "book",
        help="Directory for downloaded images (default: public/images/book)",
    )
    parser.add_argument(
        "--images-url",
        default="/images/book",
        help="URL prefix used for image links in Markdown (default: /images/book)",
    )
    parser.add_argument(
        "--no-images",
        action="store_true",
        help="Do not download images; link to the original remote images instead",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.1,
        help="Delay in seconds between page requests (default: 0.1)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    base_url = args.base_url
    if not base_url.endswith("/"):
        base_url += "/"

    out_dir: Path = args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"Fetching index: {base_url}")
    index_html = fetch_text(base_url)
    pages = discover_pages(index_html, base_url)

    images = ImageDownloader(
        base_url=base_url,
        images_dir=args.images_dir,
        images_url=args.images_url,
        enabled=not args.no_images,
    )
    converter = MarkdownConverter(base_url, images.resolve)

    tasks: list[tuple[str, int]] = []
    seen: set[str] = set()
    for page in pages:
        if page not in seen:
            seen.add(page)
            tasks.append((page, len(tasks) + 1))

    failures = 0
    position = 0
    while position < len(tasks):
        relative, order = tasks[position]
        position += 1
        markdown_name = output_name_for(relative)
        source_url = urllib.parse.urljoin(base_url, relative)
        print(f"[{position}/{len(tasks)}] {markdown_name}")
        try:
            html = fetch_text(source_url)
            if args.delay > 0:
                time.sleep(args.delay)
            content, title = extract_content(html)

            # Keep the nested pages of Appendix A, but do not add other
            # linked pages as separate top-level chapters.
            for link in discover_page_links(content, source_url, base_url):
                if link.startswith("appendix-a-cli/") and link not in seen:
                    seen.add(link)
                    tasks.append((link, len(tasks) + 1))

            markdown = converter.convert(content, source_url)
            output = build_frontmatter(title, source_url, order) + markdown
            destination = out_dir / Path(markdown_name)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(output, encoding="utf-8")
        except Exception as exc:
            failures += 1
            print(f"  error: {exc}", file=sys.stderr)

    total = len(tasks)
    print(f"\nDone: {total - failures}/{total} pages written to {out_dir}")
    if failures:
        print(f"{failures} page(s) failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
