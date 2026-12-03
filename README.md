# Official documents for Animexx e. V

All official documents for the Animexx e. V. can be found here.

## Local project setup

### Dependencies

- Docker (Desktop)
- Visual Studio Code with Dev Containers extension.

**Open the project with a [dev container](https://code.visualstudio.com/docs/devcontainers/containers).**

## Local preview

The site is built with [Astro Starlight](https://starlight.astro.build). The documents are located in `src/content/docs/`, images and fonts in `public/`.

To create a local preview, run the following commands:

```sh
yarn install
yarn run dev
```

To build the static site into `dist/`, run `yarn run build`.

## Export Markdown as Document

Use the `render.py` script to convert a single Markdown file to HTML.

### Prerequisites

Install [pandoc](https://pandoc.org) and make sure it is available in your `PATH`.

### Usage

```bash
python ./scripts/render.py ./FILE.md
```

The script writes `FILE.html` next to the Markdown file. Use `-o` to specify a different output path.

## Export Diff as Document

Use the `diff.py` script to generate an HTML document highlighting the differences between two Markdown files. The script first converts both files to HTML using `pandoc` and then compares them with `wdiff`. Additions are highlighted in green, while deletions are highlighted in red.

### Prerequisites

The following tools must be installed and available in your `PATH`:

- [pandoc](https://pandoc.org)
- `wdiff`

### Usage

```bash
python ./scripts/diff.py ./OLD.md ./NEW.md
```

The generated HTML file can be opened in any web browser and printed or exported as a PDF.
