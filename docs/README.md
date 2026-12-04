# Project slideshow

Open `index.html` in a browser. The checked-in slideshow works offline and needs no notebook execution, Ruby installation, CDN, or server.

- Left/right arrows or Space: navigate.
- Esc: slide overview.
- F: full screen.
- For printing, open `index.html?print-pdf` through a local server and print to PDF using landscape orientation and background graphics.

## Edit slides

Edit the numbered Markdown files in `_posts/`. Text after `<!-- notes -->` becomes hidden speaker/source notes in the HTML. Run `python docs/build.py` from the project root to rebuild `index.html`. The builder requires the Python `Markdown` package. This is a small document build script, not notebook execution.

`template.html` controls navigation and dimensions; `assets/theme.css` controls styling. Commit the regenerated `index.html` with the slide sources when you are ready.

## GitHub Pages

After you review and push these files yourself, configure the repository's GitHub Pages source to your branch's `/docs` folder. `.nojekyll` makes Pages serve the generated static slideshow. This has not been published or configured automatically.

## Reference and provenance

The course reference is https://github.com/tulane-cmps6730/sample-project/tree/main/docs . This draft follows its Reveal.js format, 1000 by 920 canvas, and numbered Markdown slide workflow. It uses prebuilt static HTML instead of the reference's Jekyll build and Reveal submodule, so direct local preview works.

The visual reference is https://vet3whale.github.io/ . The slideshow uses the same Fraunces variable font, warm off-white background, charcoal text, restrained rules, left-aligned typography, and automatic dark mode. It follows the browser/OS color preference, like the portfolio.

Reveal.js 5.2.1 is vendored from https://github.com/hakimel/reveal.js/tree/5.2.1 with its MIT license. Fraunces comes from the portfolio's public font asset and uses the SIL Open Font License in `assets/fonts/LICENSE-Fraunces.txt`. Unused Open Sans files from the initial course-style draft remain available under their Apache 2.0 license in `assets/fonts/LICENSE.txt`.

Results remain validation-only. The latest verified export is `bart-selected-20261201T030635Z`, from `sweep_runs/lr9e-05_ep20/checkpoint-255` (learning rate 9e-5, 20 configured epochs, TSV targets). The December 1 comparison archives both report 28/40 exact matches (70%), including 20/32 positives and 8/8 negatives, with zero invalid outputs. Untuned BART scores 0/40 with both zero-shot and one-shot prompting. The extracted archives are preserved under `results/bart_validation_20261201T223134Z_a75b92/` and `results/bart_oneshot_validation_20261201T223616Z_ae1004/`. Sweep tables use Notebook 02's recorded scorer; the selected checkpoint also scores 70% with the corrected comparison parser. Rules/API baselines, final scorer reconciliation, and held-out testing remain pending. Sources for individual claims are recorded in the slide notes.
