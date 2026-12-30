import { getCollection, type CollectionEntry } from 'astro:content';

export type BookEntry = CollectionEntry<'book'>;

/** Reads and sorts the Markdown files from the `book` content collection. */
export async function getBookEntries(): Promise<BookEntry[]> {
	const entries = await getCollection('book');
	return entries
		.filter((entry) => entry.id !== 'index')
		.sort((a, b) => a.data.order - b.data.order || a.data.title.localeCompare(b.data.title));
}

export function getBookPath(entry: BookEntry): string {
	return `/book/${entry.id}/`;
}

export function getChapterNeighbors(entry: BookEntry, entries: BookEntry[]) {
	const index = entries.findIndex((item) => item.id === entry.id);
	return {
		previous: index > 0 ? entries[index - 1] : undefined,
		next: index >= 0 && index < entries.length - 1 ? entries[index + 1] : undefined,
	};
}
