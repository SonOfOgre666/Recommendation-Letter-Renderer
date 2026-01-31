<div align="center">
<h1>RenderLetter</h1>

_Recommendation letter generator for academics and professionals_

[![test](https://github.com/renderletter/renderletter/actions/workflows/test.yaml/badge.svg?branch=main)](https://github.com/renderletter/renderletter/actions/workflows/test.yaml)
[![coverage](https://coverage-badge.samuelcolvin.workers.dev/renderletter/renderletter.svg)](https://coverage-badge.samuelcolvin.workers.dev/redirect/renderletter/renderletter)
[![docs](<https://img.shields.io/badge/docs-mkdocs-rgb(0%2C79%2C144)>)](https://docs.renderletter.com)
[![pypi-version](<https://img.shields.io/pypi/v/renderletter?label=PyPI%20version&color=rgb(0%2C79%2C144)>)](https://pypi.python.org/pypi/renderletter)
[![pypi-downloads](<https://img.shields.io/pepy/dt/renderletter?label=PyPI%20downloads&color=rgb(0%2C%2079%2C%20144)>)](https://pypistats.org/packages/renderletter)

</div>

Write your recommendation letter as YAML, then run RenderLetter,

```bash
renderletter render Letter.yaml
```

and get a PDF with perfect typography. No template wrestling. No broken layouts. Consistent spacing, every time.

With RenderLetter, you can:

- Version-control your letters — they're just text.
- Focus on content — don't worry about the formatting.
- Get perfect typography — pixel-perfect alignment and spacing, handled for you.

A YAML file like this:

```yaml
letter:
  recommender_name: Prof. Jane Smith
  recommender_title: Professor of Computer Science
  recommender_organization: Massachusetts Institute of Technology
  recommender_email: jsmith@mit.edu

  candidate_name: John Doe
  candidate_position: PhD Program in Machine Learning

  recipient_name: Dr. Sarah Johnson
  recipient_title: Director of Graduate Admissions
  recipient_organization: Stanford University

  date: 2024-01-30

  opening_paragraph: |
    I am writing to enthusiastically recommend John Doe for admission to your
    PhD program in Machine Learning...

  body_paragraphs:
    - title: Research Excellence
      content: |
        John has demonstrated exceptional research capabilities...

    - bullets:
        - Published 3 papers in top-tier conferences
        - Awarded Best Student Paper at NeurIPS 2023
        - Maintained 4.0 GPA in graduate coursework

  closing_paragraph: |
    In summary, I give John my highest recommendation without reservation...
```

becomes one of these PDFs. Click on the images to preview.

| [![Classic Theme Example of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/classic.png)](https://github.com/renderletter/renderletter/blob/main/examples/John_Doe_ClassicTheme_LETTER.pdf)    | [![Engineeringresumes Theme Example of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/engineeringresumes.png)](https://github.com/renderletter/renderletter/blob/main/examples/John_Doe_EngineeringresumesTheme_LETTER.pdf) | [![Sb2nov Theme Example of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/sb2nov.png)](https://github.com/renderletter/renderletter/blob/main/examples/John_Doe_Sb2novTheme_LETTER.pdf) |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [![Modernletter Theme Example of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/modernletter.png)](https://github.com/renderletter/renderletter/blob/main/examples/John_Doe_ModernletterTheme_LETTER.pdf) | [![Engineeringclassic Theme Example of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/engineeringclassic.png)](https://github.com/renderletter/renderletter/blob/main/examples/John_Doe_EngineeringclassicTheme_LETTER.pdf) | ![Custom themes can be added.](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/customtheme.png)                                                                                        |


## JSON Schema

RenderLetter's JSON Schema lets you fill out the YAML interactively, with autocompletion and inline documentation.

![JSON Schema of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/json_schema.gif)


## Extensive Design Options

You have full control over every detail.

```yaml
design:
  theme: classic
  page:
    size: us-letter
    top_margin: 0.7in
    bottom_margin: 0.7in
    left_margin: 0.7in
    right_margin: 0.7in
    show_footer: true
    show_top_note: true
  colors:
    body: rgb(0, 0, 0)
    name: rgb(0, 79, 144)
    headline: rgb(0, 79, 144)
    connections: rgb(0, 79, 144)
    section_titles: rgb(0, 79, 144)
    links: rgb(0, 79, 144)
    footer: rgb(128, 128, 128)
    top_note: rgb(128, 128, 128)
  typography:
    line_spacing: 0.6em
    alignment: justified
    date_and_location_column_alignment: right
    font_family: Source Sans 3
  # ...and much more
```

![Design Options of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/design_options.gif)

> [!TIP]
> Want to set up a live preview environment like the one shown above? See [how to set up VS Code for RenderLetter](https://docs.renderletter.com/user_guide/how_to/set_up_vs_code_for_renderletter).

## Strict Validation

No surprises. If something's wrong, you'll know exactly what and where. If it's valid, you get a perfect PDF.

![Strict Validation Feature of RenderLetter](https://raw.githubusercontent.com/renderletter/renderletter/main/docs/assets/images/validation.gif)


## Any Language

Fill out the locale field for your language.

```yaml
locale:
  language: english
  last_updated: Last updated in
  month: month
  months: months
  year: year
  years: years
  present: present
  month_abbreviations:
    - Jan
    - Feb
    - Mar
  ...
```

## Get Started

Install RenderLetter (Requires Python 3.12+):

```
pip install "renderletter[full]"
```

Create a new letter yaml file:

```
renderletter new "Prof. Jane Smith" --candidate "John Doe"
```

Edit the YAML, then render:

```
renderletter render "John_Doe_CV.yaml"
```

For more details, see the [user guide](https://docs.renderletter.com/user_guide/).
