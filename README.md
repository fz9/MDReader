# 📄 Markdown Reader

A simple and elegant Python desktop application for reading, editing, and printing markdown files.

## Features

- **Live Preview**: Edit markdown and see the rendered result in real-time
- **Print Support**: Print your markdown documents with system printer integration
- **Dual View**: Switch between editor + preview mode and preview-only mode
- **File Management**: Open, save, and save-as functionality for markdown files
- **Syntax Highlighting**: Beautiful rendering with GitHub-style CSS
- **Keyboard Shortcuts**: Standard shortcuts for common operations
- **Multiple Formats**: Support for .md, .markdown, .mdown, and .mkd files

## Screenshots

The application features a clean, intuitive interface with:
- Split-pane view for editing and preview
- Tabbed interface for different viewing modes
- Full menu bar and toolbar for easy access to features
- Print preview functionality

![Split View](screenshot.png)
![View Only](screenshot-2.png)

## Download & Quick Start

### 🚀 Option 1: Download Executable (Recommended)

**For Windows users who want to get started immediately:**

1. **Download the latest release**
   - Go to [Releases](../../releases)
   - Download `MarkdownReader.exe` from the latest version
   - No Python installation required!

2. **Run the application**
   - Double-click `MarkdownReader.exe` to start
   - The application will open with a welcome message
   - Use `File → Open` to load your markdown files

3. **Optional: Set as default for .md files**
   - Right-click any `.md` file
   - Choose "Open with" → "Choose another app" 
   - Browse to `MarkdownReader.exe`
   - Check "Always use this app to open .md files"

**System Requirements for Executable:**
- Windows 10 or later
- No additional software needed
- ~37MB download size

### 🛠️ Option 2: Run from Source

For developers or users who prefer running from Python source:

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

### Setup

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd MDReader
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install PyQt5==5.15.9 markdown==3.5.1
   ```

## Usage

### For Executable Users

Simply double-click `MarkdownReader.exe` and start using the application! You can also:
- Drag and drop `.md` files onto the executable to open them
- Open markdown files by double-clicking (if set as default application)

### For Source Users

**Method 1: Run without arguments**
```bash
python markdown_reader.py
```

**Method 2: Open a specific file**
```bash
python markdown_reader.py path/to/your/file.md
```

**Method 3: Use the launcher script**
```bash
python run.py
```

### Application Features

#### Opening Files
- Use `File > Open` or `Ctrl+O` to open markdown files
- Supported extensions: `.md`, `.markdown`, `.mdown`, `.mkd`
- Files can also be opened via command line argument

#### Editing and Preview
- **Editor & Preview Tab**: Split view with live editing and preview
- **Preview Only Tab**: Clean preview mode perfect for reading and printing
- Changes in the editor automatically update the preview

#### Saving Files
- `File > Save` or `Ctrl+S` to save current file
- `File > Save As` or `Ctrl+Shift+S` to save with new name

#### Printing
- `File > Print Preview` to preview before printing
- `File > Print` or `Ctrl+P` to print directly
- Uses system print dialogs for printer selection and settings

#### Keyboard Shortcuts
- `Ctrl+O` - Open file
- `Ctrl+S` - Save file
- `Ctrl+Shift+S` - Save as
- `Ctrl+P` - Print
- `F5` - Refresh preview
- `Ctrl+Q` - Quit application

## Supported Markdown Features

The application supports standard Markdown syntax plus extensions:

- **Headers** (`#`, `##`, `###`, etc.)
- **Emphasis** (`*italic*`, `**bold**`)
- **Lists** (ordered and unordered)
- **Links** and **Images**
- **Code blocks** with syntax highlighting
- **Tables**
- **Blockquotes**
- **Horizontal rules**
- **Table of Contents** (automatic generation)

## Technical Details

### Built With
- **Python 3.6+**
- **PyQt5** - GUI framework
- **markdown** - Markdown to HTML conversion
- **markdown.extensions** - Additional markdown features

### Architecture
- Clean MVC-style architecture
- Modular design for easy extension
- Cross-platform compatibility (Windows, macOS, Linux)

## Troubleshooting

### For Executable Users

**"Windows Defender/Antivirus blocking the executable"**
- This is normal for unsigned executables. Click "More info" → "Run anyway" 
- You can add `MarkdownReader.exe` to your antivirus exclusions if needed

**"Application won't start or crashes immediately"**
- Ensure you're running Windows 10 or later
- Try running as administrator
- Check Windows Event Viewer for detailed error messages

**"File associations not working"**
- Re-run the file association setup from the Quick Start section
- Make sure the path to `MarkdownReader.exe` is correct

### For Source Users

**"ImportError: No module named 'PyQt5'"**
- Solution: Install PyQt5 with `pip install PyQt5`

**"File not opening"**
- Ensure the file has a supported extension (.md, .markdown, .mdown, .mkd)
- Check file permissions and encoding (UTF-8 recommended)

**"Print not working"**
- Ensure you have system printers installed and configured
- Try print preview first to verify rendering

### System Requirements

**For Executable:**
- **Windows**: Windows 10 or later
- No additional software required

**For Source Installation:**
- **Windows**: Windows 7 or later
- **macOS**: macOS 10.12 or later  
- **Linux**: Most modern distributions with X11
- Python 3.6+ and PyQt5

## Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Submitting pull requests

## License

This project is open source and available under the MIT License.

## Author

Created as a simple, efficient markdown reader and editor for daily use.

---

*Enjoy using Markdown Reader! If you find it useful, please consider starring the repository.*
