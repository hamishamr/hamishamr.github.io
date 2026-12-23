# HAMISH website

Markdown with Jekyll and the academic website template selected for this project.

## Local preview

```sh
cd /home/umairahmed/Documents/Working_dir_1/HAMISH_githubio_webpage
./bin/preview
```

Open http://127.0.0.1:4000. Refresh after editing Markdown. Restart the preview
when changing `_config.yml` or Ruby plugins. Stop it with Ctrl+C.

The preview includes a correction for WEBrick's conditional video requests.
While the server is running, check video downloads, seeking and cache validation with:

```sh
python3 bin/check-video-serving.py
```

To build without serving:

```sh
./bin/jekyll build --strict_front_matter
```

`_site/` is Jekyll's generated website. It contains the rendered pages and copies
of their assets. Do not edit it. Jekyll recreates it from the source files, and
Git ignores it.

## Content

| Location | Purpose |
| --- | --- |
| `_pages/` | Home, methods, simulations, documentation, publications and contributors |
| `_pages/user-guide/` | Web chapters converted from `hamuser.tex`, version 2.16, April 2026 |
| `assets/ref.bib` | Publication references, including the stencil report DOI |
| `images/` | Logo, contributor portraits and scientific figures |
| `videos/` | The three combined simulation movies |
| `_config.yml` | Site settings and navigation |

Simulations uses one gallery item per case. Keep related panels together.
The gallery is written in Markdown:

```liquid
{% gallery %}
### Case name
![Description of the complete figure](figure.svg)

Case conditions and explanation.

---
### Another case
![Description of the movie](movie.mp4){: poster="preview.jpg" }

Case conditions and explanation.
{% endgallery %}
```

The renderer in `_plugins/gallery.rb` uses the template's existing styles.
`_plugins/markdown_video.rb` renders MP4 entries as native video players.
Figures enlarge on the same page.

## Regenerating documentation and media

- `bin/convert-user-guide.py`: convert `hamuser.tex` to the web chapters. Uses
  Pandoc and LaTeX for conversion and equation numbering. No public PDF is made.
- `bin/group-simulation-figures.py`: group unchanged image panels into one SVG
  for the channel-flow and parallel-performance cases. TGV uses Figure 12 from the paper.
- `bin/prepare-videos.py`: rebuild the quenching movie and heat-release comparison.
- `bin/compose-slide-29.py`: rebuild the boundary-layer movie with slide annotations.
- `bin/compose-slide-32.py`: rebuild the three pressure cases in one movie.

Video preparation uses FFmpeg and exports 3840 × 2160 H.264 movies with
lossless PNG posters. Slide text is rendered from the original vector content
at the export resolution. `bin/video_quality.py` holds the shared settings. Slide 29 also uses Poppler and librsvg.
Source decks, LaTeX, extracted originals, previous exports and review records
are kept under `.local/`. These are excluded from Git and the generated site.
Local dependencies and temporary files also stay there.

## Template and deployment

`_includes/`, `_layouts/` and `_sass/` contain the selected template. `_plugins/`
contains Jekyll renderers. `bin/` contains the preview and preparation helpers.
`.bundle/` points Bundler at `.local/vendor/bundle/`. `.jekyll-cache/` is a
regenerable Jekyll cache. `.github/` contains the GitHub Pages workflow.

The site has not been published. For deployment, select GitHub Actions in the
repository's Pages settings and check the branch in `.github/workflows/deploy.yml`.
The template licence is retained in `LICENSE`.
