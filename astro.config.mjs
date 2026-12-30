// @ts-check
import { defineConfig } from 'astro/config';
import { satteri } from '@astrojs/markdown-satteri';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

/** Rewrite relative `.md` links from the scraped files to Astro chapter routes. */
function rewriteBookLinks() {
	return {
		name: 'rewrite-book-links',
		element: {
			filter: ['a'],
			visit(node, ctx) {
				const href = node.properties?.href;
				if (
					typeof href !== 'string' ||
					/^[a-z][a-z0-9+.-]*:/i.test(href) ||
					href.startsWith('#')
				) {
					return;
				}

				const [pathname, hash] = href.split('#', 2);
				if (!pathname.endsWith('.md')) return;

				let currentDir = '';
				if (ctx.fileURL) {
					const filePath = fileURLToPath(ctx.fileURL).replaceAll('\\', '/');
					const marker = '/src/content/book/';
					const markerIndex = filePath.lastIndexOf(marker);
					if (markerIndex !== -1) {
						currentDir = path.posix.dirname(filePath.slice(markerIndex + marker.length));
					}
				}

				const withoutExt = pathname.slice(0, -3);
				const joined = path.posix.join(currentDir, withoutExt);
				const target = path.posix.normalize(joined === '' ? 'index' : joined);
				const route = target === 'index' ? '/' : `/book/${target}/`;
				ctx.setProperty(node, 'href', `${route}${hash ? `#${hash}` : ''}`);
			},
		},
	};
}

// https://docs.astro.build
export default defineConfig({
	markdown: {
		processor: satteri({
			hastPlugins: [rewriteBookLinks()],
		}),
	},
});
