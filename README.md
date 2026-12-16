# math edu 4all

A static website: mathematics notes (PDF) with Mathematica notebooks. It needs no server software and no database, so it can be put on any web host as it is.

## Contents

| Path | Contents |
| --- | --- |
| `index.html` | Home page with the list of modules |
| `assets/module.css` | Styles of the module pages |
| `mathematical_logic_module/index.html` | Module page: PDF notes and programs |
| `mathematical_logic_module/foundations.pdf` | The notes |
| `mathematical_logic_module/programs/` | Notebooks C0S1-C0S7 and the programs page |
| `vector_spaces_module/index.html` | Module page of Vector Spaces |
| `vector_spaces_module/vector_spaces.pdf` | The notes |
| `vector_spaces_module/programs/` | Notebooks C2S1-C2S9 and the programs page |

Keep the folders together: the pages and the PDF use relative links (for example, the notebook links in the PDF point to `programs/` beside it).

## Publishing

Upload the **contents** of this folder (not a ZIP of it) to the root of the web space, so that `index.html` is at the top. Examples:

- Netlify Drop (https://app.netlify.com/drop): drag the folder onto the page.
- GitHub Pages: upload the files to a public repository and enable Pages (branch `main`, folder `/ (root)`). The empty file `.nojekyll` is for GitHub Pages.
- Any university or personal web space: copy the files with its upload tool.

## Adding material

The file lists are written into the pages. When you add or rename a PDF or notebook, add a matching line to `mathematical_logic_module/index.html` (and, for notebooks, to `mathematical_logic_module/programs/index.html`).
