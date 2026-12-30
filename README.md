# math edu 4all

A static website: mathematics notes (PDF) with Mathematica notebooks. It needs no server software and no database, so it can be put on any web host as it is.

## Contents

| Path | Contents |
| --- | --- |
| `index.html` | Home page with the list of modules |
| `assets/module.css` | Styles of the module pages |
| `mathematical_logic_module/index.html` | Module page of Foundations |
| `mathematical_logic_module/<chapter folder>/` | One folder per chapter: its PDF, its notebooks and a zip of the notebooks |
| `vector_spaces_module/index.html` | Module page of Vector Spaces |
| `vector_spaces_module/<chapter folder>/` | One folder per chapter (Chapter 0 overview and Chapters 1-10): its PDF, its notebooks and a zip of the notebooks |
| `tools/build_site.py` | Writes the home page, the guide, the reader and the module pages from the lists in the script |

Keep the folders together: the pages and the PDF use relative links (for example, the notebook links in the PDF point to `programs/` beside it).

## Publishing

Upload the **contents** of this folder (not a ZIP of it) to the root of the web space, so that `index.html` is at the top. Examples:

- Netlify Drop (https://app.netlify.com/drop): drag the folder onto the page.
- GitHub Pages: upload the files to a public repository and enable Pages (branch `main`, folder `/ (root)`). The empty file `.nojekyll` is for GitHub Pages.
- Any university or personal web space: copy the files with its upload tool.

## Adding material

The file lists are kept in `tools/build_site.py` (lists `FOUND`, `VEC` and the overviews `FOUND0`, `VEC0`). After adding or renaming a PDF or notebook in a chapter folder, add it to the list and run `python3 tools/build_site.py` from the repository root; it rewrites the pages and the zips of the notebooks.
