<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/mbio-notes-logo-dark.svg">
    <img src="assets/logo/mbio-notes-logo-light.svg" alt="microBiology Notes" width="420">
  </picture>
</p>

<p align="center"><strong>Microbiology notes, written as a Quarto book.</strong></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/content-CC%20BY--NC--SA%204.0-lightgrey.svg" alt="Content license: CC BY-NC-SA 4.0"></a>
  <a href="LICENSE-CODE"><img src="https://img.shields.io/badge/code-MIT-blue.svg" alt="Code license: MIT"></a>
</p>

<p align="center">
  <a href="https://anv.life">anv.life</a> ·
  <a href="#contents">Contents</a> ·
  <a href="#build-locally">Build locally</a> ·
  <a href="#contributing">Contributing</a>
</p>

---

## About

**microBiology Notes** (`mbio-notes`) is an open compilation of microbiology notes. It covers the subject from its history and basic techniques through microbial growth, metabolism, genetics and diversity, immunology and medical microbiology, to food, industrial, environmental and agricultural microbiology, with genetic engineering and omics along the way. Each chapter cites its sources, so you can follow any topic back to the original papers.

The notes are written for undergraduate and postgraduate students, and for anyone who wants a compact, referenced overview of the field. They are part of [anv.life](https://anv.life) (Analysis Venue), alongside the tutorials on Linux, bacterial genomics and metagenomics.

> [!NOTE]
> Most of the text is drafted with Claude (Opus 5.5) and curated, fact-checked and edited by me. Each chapter lists the works it cites, so claims can be checked against the original sources.

> **Status:** early draft. Chapters are added one part at a time. The table below is the plan, not yet the finished book.

## Contents

Twelve parts, ordered like a standard microbiology textbook.

| Part | Chapters |
|---|---|
| **I. Foundations** | History and Scope of Microbiology · Microscopy and Staining · Prokaryotic Cell Structure |
| **II. Microbial Growth and Control** | Microbial Nutrition · Culture Media and Pure Cultures · Microbial Growth · Control of Microorganisms |
| **III. Microbial Metabolism** | Metabolism and Carbon Assimilation |
| **IV. Molecular Biology and Genetics** | DNA Replication · Transcription · RNA Processing and Types of RNA · Translation and Protein Targeting · Regulation of Gene Expression · Bacterial Gene Transfer and Mapping |
| **V. Genetic Engineering and Omics** | Tools of Gene Manipulation · Gene Cloning and Libraries · Expression of Cloned Genes · PCR and Molecular Fingerprinting · Mutagenesis, Blotting and Gene Silencing · Gene Therapy · Sequencing and Genomics · Proteomics |
| **VI. Microbial Diversity** | Bacterial Taxonomy and Identification · Mycoplasma, Rickettsia, Chlamydia and Actinomycetes · Archaea and Extremophiles · Fungi · Microalgae and Protozoa · Viruses: Structure, Classification and Replication · Plant Viruses · Animal Viruses |
| **VII. Environmental and Marine Microbiology** | Microbial Ecology and Biogeochemical Cycles · Bioleaching · Bioremediation and Xenobiotics · Marine Microbiology, Biofouling and Corrosion |
| **VIII. Immunology** | Overview of the Immune System · Antibodies · Lymphocytes and Their Receptors · MHC and Antigen Presentation · Immune Responses · Tolerance and Hypersensitivity · Antigen-Antibody Reactions · Immunodiagnostics |
| **IX. Medical Microbiology** | Clinical Specimens and Laboratory Diagnosis · Epidemiology and Infections in the Community and Hospital · Staphylococci and Streptococci · Corynebacterium, Bacillus and Clostridium · Mycobacterium · Gram-negative Bacteria and Spirochaetes · Antimicrobial Agents · Antimicrobial Susceptibility and Resistance · Viral Diagnosis, Vaccines and Antivirals |
| **X. Food Microbiology** | Microbiology of Foods · Food Safety · Food Spoilage and Preservation |
| **XI. Industrial Microbiology** | Fermentation Technology · Downstream Processing · Microbial Products |
| **XII. Agricultural Microbiology and Nanobiotechnology** | Plant-Microbe Interactions and Biofertilizers · Genetic Engineering of Crops · Nanobiotechnology in Agriculture |
| **Appendices** | Laboratory Techniques and Biosafety · Glossary · Organism and Topic Index |

## Build locally

You need [Quarto](https://quarto.org/docs/get-started/) installed.

```bash
git clone https://github.com/anw-sh/mbio-notes.git
cd mbio-notes
quarto preview   # live preview in the browser
quarto render    # full build into _book/
```

## Repository layout

```
mbio-notes/
├── _quarto.yml       # book configuration: chapters, theme, output
├── _brand.yml        # light and dark logos
├── index.qmd         # preface
├── chapters/         # one folder per part, one .qmd per chapter
├── images/           # figures used in the chapters
├── references.bib    # bibliography
├── csl/              # citation style (ASM, numbered)
├── badges.json       # organism and section badge definitions (see TAGS.md)
├── filters/          # Lua filter that renders the badges
├── scripts/          # build helpers: badge index, icons
└── assets/
    ├── logo/         # logo, favicon and social preview image
    └── theme/        # themes, badge and book styles
```

## Contributing

Corrections, clearer explanations and figure suggestions are welcome.

- **Found an error?** [Open an issue](https://github.com/anw-sh/mbio-notes/issues) with the chapter name and what should change.
- **Want to edit text?** Fork the repo, change one chapter per pull request, and check that `quarto render` builds without errors.

## License

The book content (chapter text, figures and other written material) is licensed under [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/) (CC BY-NC-SA 4.0). You may share and adapt it for non-commercial purposes, with credit, as long as you release your adaptations under the same license. See [LICENSE](LICENSE).

The code in `filters/` and `scripts/` is released under the [MIT License](LICENSE-CODE).

## Author

**Anwesh Maile** · [anv.life](https://anv.life) · [github.com/anw-sh](https://github.com/anw-sh)