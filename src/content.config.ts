import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const book = defineCollection({
	loader: glob({ pattern: '**/*.md', base: './src/content/book' }),
	schema: z.object({
		title: z.string(),
		source: z.string().url().optional(),
		order: z.number().default(0),
	}),
});

export const collections = { book };
