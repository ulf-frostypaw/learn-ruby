# Learn Ruby the Hard Way (traducción al español)

Traducción al español de [Learn Ruby the Hard Way](http://learnrubythehardway.org/book/) (*Learn Ruby the Hard Way, 3rd Edition* de Zed A. Shaw), creada por **Ulf FrostyPaw** como guía personal para aprender más sobre Ruby. Cualquiera puede modificar o replicar este repositorio dando atribución a los respectivos autores de las obras.

## Tecnologías

- [Astro](https://astro.build) para la generación del sitio estático.
- Markdown como formato de los capítulos.
- [Bun](https://bun.sh) como gestor de paquetes.

## Comandos

| Comando | Acción |
| --- | --- |
| `bun install` | Instala las dependencias |
| `bun dev` | Inicia el servidor de desarrollo en `http://localhost:4321` |
| `bun build` | Genera el sitio de producción en `dist/` |
| `bun preview` | Previsualiza el sitio generado |

## Estructura

```text
/
├── public/           # Recursos estáticos e imágenes
├── src/
│   ├── content/book/ # Capítulos en Markdown (colección `book`)
│   ├── layouts/      # Plantilla base
│   ├── lib/          # Orden y navegación del libro
│   ├── pages/        # Índice y páginas de capítulos
│   └── styles/       # Estilos globales
└── astro.config.mjs  # Configuración de Astro
```

## Créditos

- Contenido original: [Learn Ruby the Hard Way](http://learnrubythehardway.org/book/) © Zed A. Shaw.
- Traducción al español: Ulf FrostyPaw.

Esta es una traducción no oficial con fines educativos. Puedes modificar o replicar este repositorio siempre que des atribución a sus respectivos autores.
