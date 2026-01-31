# RenderLetter Technical Specification

## Overview

**RenderLetter** is a Typst-based recommendation letter generator for academics and professionals. It allows users to write recommendation letters in YAML format and render them to professionally formatted PDFs with perfect typography.

**Version**: 2.6
**License**: MIT
**Repository**: https://github.com/renderletter/renderletter
**Documentation**: https://docs.renderletter.com

---

## Purpose

RenderLetter solves the problem of creating professionally formatted recommendation letters by:
- Separating content from presentation
- Ensuring consistent typography and spacing
- Enabling version control through plain text YAML files
- Supporting multiple themes and languages
- Generating multiple output formats (PDF, PNG, Markdown, HTML, Typst)

---

## Architecture

### High-Level Architecture

```
┌─────────────────┐
│   YAML Input    │
│  (Letter Data)  │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│   Schema Validation & Processing    │
│  (Pydantic Models + Custom Logic)   │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│      Template Rendering Engine      │
│         (Jinja2 + Typst)            │
└────────┬────────────────────────────┘
         │
         ├─────────┬─────────┬─────────┬─────────┐
         ▼         ▼         ▼         ▼         ▼
      Typst      PDF       PNG      Markdown   HTML
```

### Core Components

#### 1. **CLI Module** (`src/renderletter/cli/`)
- **Entry Point**: Command-line interface powered by Typer
- **Commands**:
  - `new`: Generate sample YAML input files
  - `render`: Render YAML to multiple formats
  - `create-theme`: Create custom theme templates
- **Features**:
  - Progress tracking with Rich library
  - Auto-update checking
  - File watching for live preview

#### 2. **Schema Module** (`src/renderletter/schema/`)
- **Models**: Pydantic v2 models for data validation
- **Letter Model**: Core data structure
  - Recommender information
  - Candidate information
  - Recipient information
  - Letter metadata (date, subject, salutation)
  - Letter body (opening, body paragraphs, closing)
- **Design Model**: Theme and styling configuration
- **Locale Model**: Multi-language support (15+ languages)
- **Settings Model**: Rendering configuration

#### 3. **Renderer Module** (`src/renderletter/renderer/`)
- **Typst Generator**: Converts model to Typst markup
- **PDF Generator**: Compiles Typst to PDF
- **PNG Generator**: Renders PDF pages to images
- **Markdown Generator**: Creates markdown version
- **HTML Generator**: Converts markdown to HTML with CSS
- **Templater**: Jinja2-based template processing engine

---

## Data Model

### Letter Structure

```yaml
letter:
  # Recommender Information
  recommender_name: "Prof. Jane Smith"
  recommender_title: "Professor of Computer Science"
  recommender_organization: "Massachusetts Institute of Technology"
  recommender_email: "jsmith@mit.edu"
  recommender_phone: "+1-617-555-0100"
  recommender_address: |
    32 Vassar Street, Room 32-G744
    Cambridge, MA 02139

  # Candidate Information
  candidate_name: "John Doe"
  candidate_position: "PhD Program in Machine Learning"

  # Recipient Information
  recipient_name: "Dr. Sarah Johnson"
  recipient_title: "Director of Graduate Admissions"
  recipient_organization: "Stanford University"
  recipient_address: |
    Office of Graduate Admissions
    Stanford University
    Stanford, CA 94305

  # Letter Metadata
  date: "2024-01-30"
  subject: "Recommendation for John Doe - PhD Program Application"
  salutation: "Dear Dr. Johnson"
  closing: "Sincerely"

  # Letter Body
  opening_paragraph: |
    I am writing to enthusiastically recommend John Doe...

  body_paragraphs:
    - title: "Research Excellence"
      content: |
        John has demonstrated exceptional research capabilities...

    - title: "Key Accomplishments"
      bullets:
        - Published 3 papers in top-tier conferences
        - Awarded Best Student Paper at NeurIPS 2023

    - text: |
        Additional paragraph without a title...

  closing_paragraph: |
    In summary, I give John my highest recommendation...

  # Optional
  signature_image: "signature.png"
  letterhead_image: "letterhead.png"

# Design Configuration
design:
  theme: "classic"  # classic, modernletter, engineeringclassic, etc.
  page:
    size: "us-letter"
    top_margin: "0.7in"
    bottom_margin: "0.7in"
    left_margin: "0.7in"
    right_margin: "0.7in"
  colors:
    body: "rgb(0, 0, 0)"
    name: "rgb(0, 79, 144)"
  typography:
    font_family: "Source Sans 3"
    font_size: "10pt"
    line_spacing: "0.6em"
    alignment: "justified"

# Locale Configuration
locale:
  language: "english"  # 15+ languages supported
  month_names:
    - "January"
    - "February"
    # ...

# Rendering Settings
settings:
  current_date: "2024-01-30"
  render_command:
    typst_path: "renderletter_output/NAME_LETTER.typ"
    pdf_path: "renderletter_output/NAME_LETTER.pdf"
    markdown_path: "renderletter_output/NAME_LETTER.md"
    html_path: "renderletter_output/NAME_LETTER.html"
    png_path: "renderletter_output/NAME_LETTER.png"
```

---

## Rendering Pipeline

### Step-by-Step Process

1. **Input Validation**
   ```python
   YAML File → YAML Parser → Pydantic Models → Validated RenderLetterModel
   ```

2. **Model Processing**
   - Apply design overrides
   - Apply locale settings
   - Resolve file paths
   - Process markdown in content fields

3. **Template Rendering**
   ```python
   RenderLetterModel → Jinja2 Templates → Typst Source Code
   ```

4. **Output Generation**
   ```python
   Typst Source → Typst Compiler → PDF
                ↓
            PDF → PNG Renderer → PNG Images
                ↓
         Markdown → Markdown Processor → HTML
   ```

### Template Structure

```
templates/
├── typst/
│   ├── Preamble.j2.typ       # Document setup, fonts, colors
│   ├── Letterhead.j2.typ     # Recommender and recipient info
│   └── LetterBody.j2.typ     # Letter content with paragraphs
├── markdown/
│   ├── Letterhead.j2.md      # Header information
│   └── LetterBody.j2.md      # Letter body
└── html/
    └── Full.html             # Complete HTML document
```

---

## Themes

### Built-in Themes

1. **Classic** - Traditional professional letter format
2. **ModernLetter** - Contemporary design with clean lines
3. **EngineeringClassic** - Technical and precise layout
4. **EngineeringResumes** - Minimalist engineering style
5. **Sb2nov** - Academic style based on popular template

### Custom Themes

Users can create custom themes by:
1. Running: `renderletter create-theme mytheme`
2. Customizing Jinja2 templates in `mytheme/` folder
3. Optional: Adding Python configuration in `mytheme/__init__.py`
4. Using: `design.theme = "mytheme"` in YAML

---

## Supported Languages

RenderLetter supports 15+ languages with full localization:

- English (default)
- Danish
- Dutch
- French
- German
- Hindi
- Indonesian
- Italian
- Japanese
- Korean
- Mandarin Chinese
- Portuguese
- Russian
- Spanish
- Turkish

Locale settings control:
- Date formats
- Month names
- Default salutations and closings
- Subject prefixes

---

## Output Formats

### 1. PDF (Primary Output)
- Format: PDF 1.7
- Typography: Professional with pixel-perfect alignment
- Fonts: Embedded Source Sans 3 (via rendercv-fonts)
- Size: Typically 30-50KB for 2-page letter

### 2. PNG (Preview Images)
- One PNG per page
- High resolution (suitable for web preview)
- Size: ~300-800KB per page

### 3. Typst (Intermediate Format)
- Human-readable markup
- Can be edited manually
- Recompilable with Typst compiler

### 4. Markdown (Plain Text)
- Portable, version-controllable
- Suitable for email or web
- ~3-5KB for typical letter

### 5. HTML (Web Format)
- CSS-styled for web display
- Converts Markdown with custom CSS
- ~6-10KB for typical letter

---

## CLI Reference

### Installation

```bash
# Standard installation
pip install "renderletter[full]"

# Development installation
git clone https://github.com/renderletter/renderletter
cd renderletter
uv sync --all-extras
```

### Commands

#### Create New Letter
```bash
renderletter new "Prof. Jane Smith" --candidate "John Doe"
# Options:
#   --theme THEME       Theme to use (default: classic)
#   --locale LOCALE     Language locale (default: english)
```

#### Render Letter
```bash
renderletter render Letter.yaml
# Options:
#   --design-file FILE           Override design from file
#   --locale-file FILE           Override locale from file
#   --typst-path PATH            Output Typst path
#   --pdf-path PATH              Output PDF path
#   --png-path PATH              Output PNG path
#   --markdown-path PATH         Output Markdown path
#   --html-path PATH             Output HTML path
#   --dont-generate-[format]     Skip specific format
#   --watch                      Auto-regenerate on changes
```

#### Create Custom Theme
```bash
renderletter create-theme mytheme
```

---

## File Structure

```
renderletter/
├── src/renderletter/
│   ├── __init__.py              # Version and package info
│   ├── __main__.py              # CLI entry point
│   ├── cli/                     # Command-line interface
│   │   ├── app.py               # Main Typer app
│   │   ├── entry_point.py       # Entry function
│   │   ├── render_command/      # Render command implementation
│   │   ├── new_command/         # New command implementation
│   │   └── create_theme_command/
│   ├── renderer/                # Output generators
│   │   ├── typst.py             # Typst generation
│   │   ├── pdf_png.py           # PDF and PNG generation
│   │   ├── markdown.py          # Markdown generation
│   │   ├── html.py              # HTML generation
│   │   └── templater/           # Template engine
│   │       ├── templater.py     # Main templater
│   │       └── templates/       # Jinja2 templates
│   ├── schema/                  # Data models
│   │   ├── models/
│   │   │   ├── letter/          # Letter models
│   │   │   ├── design/          # Design models
│   │   │   ├── locale/          # Locale models
│   │   │   └── settings/        # Settings models
│   │   ├── renderletter_model_builder.py
│   │   ├── sample_generator.py
│   │   └── yaml_reader.py
│   └── exception.py             # Custom exceptions
├── tests/                       # Test suite
├── docs/                        # Documentation
├── examples/                    # Example letters
├── scripts/                     # Build scripts
├── pyproject.toml               # Package configuration
└── renderletter.spec            # PyInstaller spec
```

---

## Dependencies

### Core Dependencies
- **Jinja2** (≥3.1.6): Template rendering
- **phonenumbers** (≥9.0.19): Phone number validation
- **pydantic[email]** (≥2.10.6): Data validation
- **ruamel.yaml** (≥0.18.10): YAML parsing
- **markdown** (≥3.10): Markdown to HTML conversion

### Optional Dependencies (full installation)
- **typer** (≥0.20.0): CLI framework
- **typst** (≥0.14.4): Typst compiler for PDF
- **rendercv-fonts** (≥0.5.1): Font files
- **watchdog** (≥6.0.0): File watching
- **packaging** (≥25.0): Version checking

---

## Performance

### Rendering Performance
- **Typst Generation**: ~20-30ms
- **PDF Compilation**: ~300-400ms (first run), ~100-200ms (cached)
- **PNG Generation**: ~30-50ms per page
- **Markdown Generation**: ~10-20ms
- **HTML Generation**: ~3-5ms
- **Total**: ~400-500ms for complete letter with all formats

### Memory Usage
- **Peak Memory**: ~150-200MB during PDF compilation
- **Executable Size**: ~40-50MB (PyInstaller bundle)
- **PDF Output**: ~30-50KB for typical 2-page letter

---

## Validation & Error Handling

### Input Validation
- **Schema Validation**: Pydantic models with strict validation
- **Email Validation**: RFC-compliant email validation
- **Phone Validation**: International phone number validation
- **File Path Validation**: Path existence and accessibility checks
- **YAML Syntax**: Comprehensive YAML parsing with error messages

### Error Types
1. **RenderLetterUserError**: User-facing errors (invalid input)
2. **RenderLetterUserValidationError**: Validation failures with field location
3. **RenderLetterInternalError**: Internal errors (bugs)
4. **RenderLetterException**: Base exception class

### Error Messages
- Clear, actionable error messages
- Field location in YAML (line numbers when available)
- Suggestions for fixing common issues

---

## Testing

### Test Coverage
- **Unit Tests**: Individual components (schema, renderer, templater)
- **Integration Tests**: End-to-end rendering pipeline
- **CLI Tests**: Command-line interface functionality
- **Fixture Tests**: Sample data validation

### Running Tests
```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src/renderletter

# Run specific test file
uv run pytest tests/schema/test_renderletter_model_builder.py
```

---

## Build & Distribution

### Package Build
```bash
# Build wheel and source distribution
uv build

# Output: dist/renderletter-2.6-py3-none-any.whl
#         dist/renderletter-2.6.tar.gz
```

### Executable Build
```bash
# Create platform-specific executable
just create-executable

# Output: bin/renderletter-linux-x86_64
#         bin/renderletter-macos-ARM64
#         bin/renderletter-windows-x86_64.exe
```

### Docker Build
```bash
docker build -t renderletter:latest .
docker run -v $(pwd):/data renderletter render /data/letter.yaml
```

---

## Configuration

### Design Options

All design aspects are configurable via YAML:

- **Page**: Size, margins, headers, footers
- **Colors**: Body, headings, links, accents
- **Typography**: Fonts, sizes, spacing, alignment
- **Letter**: Letterhead position, body alignment, spacing
- **Templates**: Custom footer, date formats

### Environment Variables

- `RENDERLETTER_CACHE_DIR`: Cache directory for fonts/assets
- `RENDERLETTER_NO_UPDATE_CHECK`: Disable update checking

---

## Extensibility

### Custom Validators
Add custom validation logic by extending Pydantic models:

```python
from renderletter.schema.models.letter.letter import Letter

class CustomLetter(Letter):
    @field_validator('opening_paragraph')
    def validate_opening(cls, v):
        if len(v) < 100:
            raise ValueError('Opening too short')
        return v
```

### Custom Templates
Override default templates by placing `.j2.typ` files in same directory as input YAML.

### Custom Themes
Create complete theme packages with Python configuration and templates.

---

## Migration from RenderCV

RenderLetter is a fork of RenderCV adapted for recommendation letters:

### Key Differences
- **Data Model**: `letter` field instead of `cv` field
- **Structure**: Recommender/Candidate/Recipient instead of resume sections
- **Output**: Letter format instead of CV/resume format
- **Use Case**: Academic/professional recommendations instead of job applications

### Migration Completed
- ✅ All imports updated from rendercv to renderletter
- ✅ All models updated (RenderCVModel → RenderLetterModel)
- ✅ All CLI commands updated
- ✅ All documentation updated
- ✅ All tests updated (44 test files)
- ✅ Example files rewritten with letter content

---

## License & Attribution

**License**: MIT License

**Based On**: RenderCV by Sina Atalay
- Original Project: https://github.com/rendercv/rendercv
- RenderLetter adapts RenderCV's architecture for recommendation letters

**Credits**:
- Typst: https://github.com/typst/typst
- Jinja2: https://palletsprojects.com/p/jinja/
- Pydantic: https://docs.pydantic.dev/

---

## Version History

### v2.6 (Current)
- Complete migration from RenderCV to RenderLetter
- Letter-specific data model and templates
- Support for 5 built-in themes
- Multi-language support (15+ languages)
- Multiple output formats (PDF, PNG, Typst, Markdown, HTML)

---

## Support & Contributing

- **Documentation**: https://docs.renderletter.com
- **Issues**: https://github.com/renderletter/renderletter/issues
- **Discussions**: https://github.com/renderletter/renderletter/discussions

### Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes with tests
4. Submit a pull request

---

**Last Updated**: January 31, 2026
**Specification Version**: 1.0
