# RenderLetter CLI Usage Guide

Complete reference for all RenderLetter command-line interface commands and options.

## Table of Contents

- [Installation](#installation)
- [Development vs Production](#development-vs-production)
- [Main Command](#main-command)
- [Commands](#commands)
  - [renderletter new](#renderletter-new)
  - [renderletter render](#renderletter-render)
  - [renderletter create-theme](#renderletter-create-theme)
- [Common Workflows](#common-workflows)
- [Examples](#examples)

---

## Installation

### For Developers (This Local Project)

This RenderLetter project uses the `rendercv` package from PyPI as a dependency but is not itself published to PyPI.

```bash
# Clone this repository
git clone https://github.com/renderletter/renderletter
cd renderletter

# Sync dependencies (installs rendercv and other dependencies)
uv sync --frozen --all-extras

# Use local commands with uv run
uv run renderletter [command]
```

> **Important:** This project depends on `rendercv` from PyPI, but the command is `renderletter` (local development only via `uv run`).

---

## Development vs Production

### **Development Mode** (This Project Only)

All commands use `uv run renderletter`:

```bash
uv run renderletter --version
uv run renderletter new "Prof. Jane Smith"
uv run renderletter render Letter.yaml
```

Use `--frozen` to use locked dependencies:

```bash
uv run --frozen renderletter render Letter.yaml
```

> **Note:** This project is local development only. It uses `rendercv` from PyPI as a dependency, but the command is `renderletter` (not `rendercv`).

---

## Main Command

```bash
uv run renderletter [OPTIONS] COMMAND [ARGS]
```

### Global Options

| Option | Short | Description |
|--------|-------|-------------|
| `--version` | `-v` | Show the version |
| `--help` | `-h` | Show help message |
| `--install-completion` | | Install shell completion |
| `--show-completion` | | Show completion script |

### Available Commands

| Command | Description |
|---------|-------------|
| `new` | Generate a YAML input file to get started |
| `render` | Render a YAML input file to PDF, Markdown, HTML, PNG |
| `create-theme` | Create a custom theme folder with editable templates |

---

## Commands

### `renderletter new`

Generate a recommendation letter YAML file to get started.

#### Usage

```bash
uv run renderletter new RECOMMENDER_NAME [OPTIONS]
```

#### Arguments

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `RECOMMENDER_NAME` | TEXT | Yes | Recommender's full name |

#### Options

| Option | Short | Type | Default | Description |
|--------|-------|------|---------|-------------|
| `--candidate` | | TEXT | "John Doe" | Candidate's full name |
| `--theme` | | TEXT | "classic" | Theme name (see available themes below) |
| `--locale` | | TEXT | "english" | Language/locale (see available locales below) |
| `--create-typst-templates` | | FLAG | false | Create editable Typst template files |
| `--create-markdown-templates` | | FLAG | false | Create editable Markdown template files |
| `--help` | `-h` | | | Show help message |

#### Available Themes

- `classic`
- `engineeringclassic`
- `engineeringresumes`
- `moderncv`
- `sb2nov`

#### Available Locales

- `english`
- `danish`
- `dutch`
- `french`
- `german`
- `hindi`
- `indonesian`
- `italian`
- `japanese`
- `korean`
- `mandarin_chineese`
- `portuguese`
- `russian`
- `spanish`
- `turkish`

#### Examples

```bash
# Basic usage
uv run renderletter new "Prof. Jane Smith"

# With candidate name
uv run renderletter new "Prof. Jane Smith" --candidate "John Doe"

# Different theme
uv run renderletter new "Dr. Emily Johnson" --theme moderncv

# Different language
uv run renderletter new "Prof. Jane Smith" --locale french

# With editable templates
uv run renderletter new "Prof. Jane Smith" --create-typst-templates

# All options combined
uv run renderletter new "Dr. Emily Johnson" --candidate "Sarah Williams" --theme moderncv --locale french --create-typst-templates
```

#### Output

Creates a YAML file named: `{Recommender_Name}_Letter_for_{Candidate_Name}.yaml`

Example: `Prof._Jane_Smith_Letter_for_John_Doe.yaml`

---

### `renderletter render`

Render a YAML input file to multiple formats (PDF, Markdown, HTML, PNG, Typst).

#### Usage

```bash
uv run renderletter render INPUT_FILE_NAME [OPTIONS]
```

#### Arguments

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `INPUT_FILE_NAME` | PATH | Yes | The YAML input file path |

#### Options

##### File Input Options

| Option | Short | Type | Description |
|--------|-------|------|-------------|
| `--design` | `-d` | PATH | Separate YAML file for "design" field |
| `--locale-catalog` | `-lc` | PATH | Separate YAML file for "locale" field |
| `--settings` | `-s` | PATH | Separate YAML file for "settings" field |

##### Output Path Options

| Option | Short | Type | Description |
|--------|-------|------|-------------|
| `--typst-path` | `-typ` | PATH | Save Typst file to specified path |
| `--pdf-path` | `-pdf` | PATH | Save PDF file to specified path |
| `--markdown-path` | `-md` | PATH | Save Markdown file to specified path |
| `--html-path` | `-html` | PATH | Save HTML file to specified path |
| `--png-path` | `-png` | PATH | Save PNG files to specified path |

##### Skip Generation Options

| Option | Short | Description |
|--------|-------|-------------|
| `--dont-generate-typst` | `-notyp` | Skip Typst generation (also skips PDF & PNG) |
| `--dont-generate-pdf` | `-nopdf` | Skip PDF generation |
| `--dont-generate-markdown` | `-nomd` | Skip Markdown generation (also skips HTML) |
| `--dont-generate-html` | `-nohtml` | Skip HTML generation |
| `--dont-generate-png` | `-nopng` | Skip PNG generation |

##### Additional Options

| Option | Short | Description |
|--------|-------|-------------|
| `--watch` | `-w` | Auto-reload when file changes (live preview) |
| `--quiet` | `-q` | Suppress all messages |
| `--YAMLLOCATION` | | Override any YAML value using dot notation |
| `--help` | `-h` | Show help message |

#### Examples

##### Basic Usage

```bash
# Render all formats
uv run renderletter render Letter.yaml

# Using frozen dependencies
uv run --frozen renderletter render Letter.yaml
```

##### Live Preview Mode

```bash
# Auto-reload on file changes
uv run renderletter render Letter.yaml --watch

# Watch mode with short flag
uv run renderletter render Letter.yaml -w
```

##### Selective Output Generation

```bash
# Only generate PDF
uv run renderletter render Letter.yaml -nomd -nohtml -nopng

# Skip PNG generation
uv run renderletter render Letter.yaml --dont-generate-png

# Only Markdown and HTML (no PDF/PNG)
uv run renderletter render Letter.yaml -nopdf -nopng
```

##### Custom Output Paths

```bash
# Custom PDF location
uv run renderletter render Letter.yaml --pdf-path ~/Desktop/MyLetter.pdf

# Custom output directory
uv run renderletter render Letter.yaml --pdf-path output/letter.pdf --html-path output/letter.html
```

##### Split Configuration Files

```bash
# Separate design file
uv run renderletter render Letter.yaml --design my_design.yaml

# Multiple separate files
uv run renderletter render Letter.yaml -d design.yaml -lc locale.yaml -s settings.yaml
```

##### Override YAML Values

```bash
# Override single value
uv run renderletter render Letter.yaml --letter.recommender_phone "+1-555-0100"

# Override multiple values
uv run renderletter render Letter.yaml --letter.date "2026-02-15" --design.theme "moderncv"

# Override nested values
uv run renderletter render Letter.yaml --design.page.top_margin "1in"
```

##### Quiet Mode

```bash
# Suppress all output messages
uv run renderletter render Letter.yaml --quiet

# Quiet with short flag
uv run renderletter render Letter.yaml -q
```

##### Combined Options

```bash
# Watch mode with custom output
uv run renderletter render Letter.yaml -w --pdf-path output/letter.pdf -nopng

# Render with multiple options and overrides
uv run renderletter render Letter.yaml -q -nomd -nohtml -nopng --letter.date "2026-02-15"
```

#### Output

By default, creates a `renderletter_output/` folder containing:
- `{Name}_LETTER.pdf` - PDF file
- `{Name}_LETTER.typ` - Typst source file
- `{Name}_LETTER.md` - Markdown file
- `{Name}_LETTER.html` - HTML file
- `{Name}_LETTER_1.png`, `{Name}_LETTER_2.png`, ... - PNG images of each page

---

### `renderletter create-theme`

Create a custom theme folder with editable Typst templates.

#### Usage

```bash
uv run renderletter create-theme THEME_NAME [OPTIONS]
```

#### Arguments

| Argument | Type | Required | Description |
|----------|------|----------|-------------|
| `THEME_NAME` | TEXT | Yes | Name for your custom theme |

#### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--help` | `-h` | Show help message |

#### Examples

```bash
# Create custom theme
uv run renderletter create-theme mytheme

# Academic theme
uv run renderletter create-theme academictheme

# Corporate style
uv run renderletter create-theme corporate_style
```

#### Output

Creates a folder named `{theme_name}/` containing editable Typst template files:
- `letter.typ.j2` - Main letter template
- Other theme-specific template files

To use your custom theme, set it in your YAML file:

```yaml
design:
  theme: mytheme
```

---

## Common Workflows

### Quick Start

```bash
# 1. Create sample file
uv run renderletter new "Prof. Jane Smith" --candidate "John Doe"

# 2. Edit the generated YAML file
nano Prof._Jane_Smith_Letter_for_John_Doe.yaml
# or
code Prof._Jane_Smith_Letter_for_John_Doe.yaml

# 3. Render to all formats
uv run renderletter render Prof._Jane_Smith_Letter_for_John_Doe.yaml
```

### Development Workflow

```bash
# 1. Create sample
uv run renderletter new "Dr. Emily Johnson" --candidate "Sarah Williams"

# 2. Start live preview
uv run renderletter render Dr._Emily_Johnson_Letter_for_Sarah_Williams.yaml --watch

# 3. Edit YAML file in another terminal/editor
# Changes auto-reload in watch mode
```

### Production PDF Only

```bash
# Generate only PDF (fastest)
uv run renderletter render Letter.yaml -nomd -nohtml -nopng -notyp

# With frozen dependencies
uv run --frozen renderletter render Letter.yaml -nomd -nohtml -nopng -notyp
```

### Custom Theme Workflow

```bash
# 1. Create custom theme
uv run renderletter create-theme corporatetheme

# 2. Edit templates in corporatetheme/ folder
nano corporatetheme/letter.typ.j2

# 3. Update YAML to use custom theme
# In your Letter.yaml:
#   design:
#     theme: corporatetheme

# 4. Render with custom theme
uv run renderletter render Letter.yaml
```

### Batch Processing

```bash
# Render multiple letters
for file in *.yaml; do
  uv run --frozen renderletter render "$file" --quiet
done
```

### Version Control Workflow

```bash
# 1. Create letter
uv run renderletter new "Prof. Jane Smith" --candidate "John Doe"

# 2. Add to git
git add Prof._Jane_Smith_Letter_for_John_Doe.yaml
git commit -m "Add recommendation letter for John Doe"

# 3. Render when needed
uv run renderletter render Prof._Jane_Smith_Letter_for_John_Doe.yaml

# 4. Gitignore output
echo "renderletter_output/" >> .gitignore
```

---

## Examples

### Complete Development Examples

```bash
# Create with all options
uv run renderletter new "Dr. Emily Johnson" \
  --candidate "Sarah Williams" \
  --theme moderncv \
  --locale french \
  --create-typst-templates

# Render with live preview and custom output
uv run renderletter render Letter.yaml \
  --watch \
  --pdf-path ~/Desktop/output.pdf \
  --dont-generate-png

# Production render with overrides
uv run --frozen renderletter render Letter.yaml \
  --quiet \
  --dont-generate-markdown \
  --dont-generate-html \
  --dont-generate-png \
  --letter.date "2026-02-15" \
  --design.theme "classic"

# Split configuration
uv run renderletter render Letter.yaml \
  --design custom_design.yaml \
  --locale-catalog french_locale.yaml \
  --settings my_settings.yaml
```

---

## Tips and Best Practices

### Performance

- Use `--dont-generate-png` if you don't need PNG outputs (faster rendering)
- Use `--quiet` in scripts to reduce output
- Use `uv run --frozen` in development to skip dependency resolution

### Live Preview Setup

1. Start watch mode:
   ```bash
   uv run renderletter render Letter.yaml --watch
   ```

2. Open the PDF in a viewer that auto-reloads (most modern PDF viewers)

3. Edit YAML in your preferred editor

4. See changes instantly on save

### Version Control

Keep in git:
- `*.yaml` files (your letter content)
- Custom theme folders

Ignore in git:
- `renderletter_output/` folder
- Generated PDF, HTML, PNG files

### Custom Themes

1. Start with existing theme:
   ```bash
   uv run renderletter create-theme mytheme
   ```

2. Edit Typst templates in `mytheme/`

3. Reference in YAML:
   ```yaml
   design:
     theme: mytheme
   ```

4. Share custom themes by committing the theme folder

---

## Troubleshooting

### Command Not Found

**Problem:** `renderletter: command not found`

**Solution:** This is a local development project only. Use `uv run` prefix:
```bash
uv run renderletter render Letter.yaml
```

### ImportError in Development

**Problem:** `ImportError` when running commands

**Solution:** Ensure dependencies are installed:
```bash
uv sync --frozen --all-extras
uv run renderletter render Letter.yaml
```

### Watch Mode Not Working

**Problem:** Changes not detected in watch mode

**Solution:** Ensure you're saving the file. Try:
```bash
uv run renderletter render Letter.yaml --watch
# Save YAML file with Ctrl+S or :w in vim
```

### PDF Not Generated

**Problem:** PDF file missing

**Solution:** Check you didn't skip PDF generation:
```bash
# Don't use --dont-generate-pdf or -nopdf
uv run renderletter render Letter.yaml
```

---

## Version

Check your version:

```bash
uv run renderletter --version
```

Current version: **2.6**

> **Note:** This project uses `rendercv` package from PyPI as a dependency.

---

*Last updated: January 31, 2026*
