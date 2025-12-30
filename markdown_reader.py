#!/usr/bin/env python3
"""
Markdown Reader - A simple Python application for viewing and printing markdown files
"""

import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTextBrowser, QVBoxLayout, 
                           QWidget, QMenuBar, QAction, QFileDialog, QMessageBox, 
                           QHBoxLayout, QToolBar, QSplitter, QTextEdit, QTabWidget)
from PyQt5.QtCore import Qt, QUrl, QTimer
from PyQt5.QtGui import QIcon, QKeySequence, QFont
from PyQt5.QtPrintSupport import QPrinter, QPrintDialog, QPrintPreviewDialog
import markdown

# Import version information
try:
    from _version import __version__
except ImportError:
    __version__ = "1.0.0"

class MarkdownReader(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_file = None
        self.markdown_content = ""
        self.is_syncing_scroll = False  # Flag to prevent infinite scroll loops
        self.init_ui()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Markdown Reader")
        self.setGeometry(100, 100, 1200, 800)
        
        # Create central widget with splitter
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout(central_widget)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        layout.addWidget(self.tab_widget)
        
        # Create splitter for source and preview
        splitter = QSplitter(Qt.Horizontal)
        
        # Create text editor for markdown source
        self.text_editor = QTextEdit()
        self.text_editor.setFont(QFont("Consolas", 10))
        self.text_editor.setPlainText("# Welcome to Markdown Reader\n\nOpen a markdown file to get started!")
        self.text_editor.textChanged.connect(self.update_preview)
        
        # Create text browser for rendered markdown
        self.text_browser = QTextBrowser()
        self.text_browser.setFont(QFont("Arial", 11))
        
        # Add widgets to splitter
        splitter.addWidget(self.text_editor)
        splitter.addWidget(self.text_browser)
        splitter.setSizes([400, 600])  # Set initial sizes
        
        # Connect scroll synchronization
        self.text_editor.verticalScrollBar().valueChanged.connect(self.sync_editor_to_preview)
        self.text_browser.verticalScrollBar().valueChanged.connect(self.sync_preview_to_editor)
        
        # Add tabs
        self.tab_widget.addTab(splitter, "Editor & Preview")
        
        # Create preview-only tab
        self.preview_browser = QTextBrowser()
        self.preview_browser.setFont(QFont("Arial", 12))
        self.tab_widget.addTab(self.preview_browser, "Preview Only")
        
        # Initial markdown rendering
        self.update_preview()
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create toolbar
        self.create_toolbar()
        
        # Set window icon (if available)
        self.setWindowIcon(self.style().standardIcon(self.style().SP_FileDialogDetailedView))
        
    def create_menu_bar(self):
        """Create the menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu('&File')
        
        # Open action
        open_action = QAction('&Open...', self)
        open_action.setShortcut(QKeySequence.Open)
        open_action.setStatusTip('Open a markdown file')
        open_action.triggered.connect(self.open_file)
        file_menu.addAction(open_action)
        
        # Save action
        save_action = QAction('&Save', self)
        save_action.setShortcut(QKeySequence.Save)
        save_action.setStatusTip('Save the current file')
        save_action.triggered.connect(self.save_file)
        file_menu.addAction(save_action)
        
        # Save As action
        save_as_action = QAction('Save &As...', self)
        save_as_action.setShortcut(QKeySequence.SaveAs)
        save_as_action.setStatusTip('Save the file with a new name')
        save_as_action.triggered.connect(self.save_file_as)
        file_menu.addAction(save_as_action)
        
        file_menu.addSeparator()
        
        # Print Preview action
        print_preview_action = QAction('Print Pre&view...', self)
        print_preview_action.setStatusTip('Preview the document before printing')
        print_preview_action.triggered.connect(self.print_preview)
        file_menu.addAction(print_preview_action)
        
        # Print action
        print_action = QAction('&Print...', self)
        print_action.setShortcut(QKeySequence.Print)
        print_action.setStatusTip('Print the markdown document')
        print_action.triggered.connect(self.print_document)
        file_menu.addAction(print_action)
        
        file_menu.addSeparator()
        
        # Exit action
        exit_action = QAction('E&xit', self)
        exit_action.setShortcut(QKeySequence.Quit)
        exit_action.setStatusTip('Exit the application')
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu('&View')
        
        # Refresh action
        refresh_action = QAction('&Refresh', self)
        refresh_action.setShortcut(QKeySequence.Refresh)
        refresh_action.setStatusTip('Refresh the markdown preview')
        refresh_action.triggered.connect(self.update_preview)
        view_menu.addAction(refresh_action)
        
        # Help menu
        help_menu = menubar.addMenu('&Help')
        
        # About action
        about_action = QAction('&About', self)
        about_action.setStatusTip('About Markdown Reader')
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
    def create_toolbar(self):
        """Create the toolbar"""
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)
        
        # Open button
        open_action = QAction('Open', self)
        open_action.setIcon(self.style().standardIcon(self.style().SP_DialogOpenButton))
        open_action.triggered.connect(self.open_file)
        toolbar.addAction(open_action)
        
        # Save button
        save_action = QAction('Save', self)
        save_action.setIcon(self.style().standardIcon(self.style().SP_DialogSaveButton))
        save_action.triggered.connect(self.save_file)
        toolbar.addAction(save_action)
        
        toolbar.addSeparator()
        
        # Print button
        print_action = QAction('Print', self)
        print_action.setIcon(self.style().standardIcon(self.style().SP_DialogNoButton))
        print_action.triggered.connect(self.print_document)
        toolbar.addAction(print_action)
        
        toolbar.addSeparator()
        
        # Refresh button
        refresh_action = QAction('Refresh', self)
        refresh_action.setIcon(self.style().standardIcon(self.style().SP_BrowserReload))
        refresh_action.triggered.connect(self.update_preview)
        toolbar.addAction(refresh_action)
        
    def open_file(self):
        """Open a markdown file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open Markdown File",
            "",
            "Markdown Files (*.md *.markdown *.mdown *.mkd);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    self.text_editor.setPlainText(content)
                    self.current_file = file_path
                    self.setWindowTitle(f"Markdown Reader - {os.path.basename(file_path)}")
                    self.update_preview()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not open file:\n{str(e)}")
                
    def save_file(self):
        """Save the current file"""
        if self.current_file:
            try:
                with open(self.current_file, 'w', encoding='utf-8') as file:
                    file.write(self.text_editor.toPlainText())
                QMessageBox.information(self, "Success", "File saved successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not save file:\n{str(e)}")
        else:
            self.save_file_as()
            
    def save_file_as(self):
        """Save the file with a new name"""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Markdown File",
            "",
            "Markdown Files (*.md);;All Files (*)"
        )
        
        if file_path:
            try:
                with open(file_path, 'w', encoding='utf-8') as file:
                    file.write(self.text_editor.toPlainText())
                self.current_file = file_path
                self.setWindowTitle(f"Markdown Reader - {os.path.basename(file_path)}")
                QMessageBox.information(self, "Success", "File saved successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not save file:\n{str(e)}")
                
    def update_preview(self):
        """Update the markdown preview"""
        try:
            # Save current scroll positions before updating
            editor_scrollbar = self.text_browser.verticalScrollBar()
            preview_scrollbar = self.preview_browser.verticalScrollBar()
            
            saved_editor_scroll = editor_scrollbar.value()
            saved_preview_scroll = preview_scrollbar.value()
            
            markdown_text = self.text_editor.toPlainText()
            
            # Configure markdown with extensions for better rendering
            md = markdown.Markdown(extensions=[
                'markdown.extensions.extra',
                'markdown.extensions.codehilite',
                'markdown.extensions.toc',
                'markdown.extensions.tables'
            ])
            
            html_content = md.convert(markdown_text)
            
            # Add CSS styling for better appearance
            styled_html = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="utf-8">
                <style>
                    body {{
                        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
                        line-height: 1.6;
                        color: #24292e;
                        max-width: none;
                        margin: 20px;
                    }}
                    h1, h2, h3, h4, h5, h6 {{
                        margin-top: 24px;
                        margin-bottom: 16px;
                        font-weight: 600;
                        line-height: 1.25;
                    }}
                    h1 {{ border-bottom: 1px solid #eaecef; padding-bottom: 10px; }}
                    h2 {{ border-bottom: 1px solid #eaecef; padding-bottom: 8px; }}
                    code {{
                        background-color: rgba(27,31,35,0.05);
                        border-radius: 3px;
                        font-size: 85%;
                        margin: 0;
                        padding: 0.2em 0.4em;
                    }}
                    pre {{
                        background-color: #f6f8fa;
                        border-radius: 6px;
                        font-size: 85%;
                        line-height: 1.45;
                        overflow: auto;
                        padding: 16px;
                    }}
                    blockquote {{
                        border-left: 4px solid #dfe2e5;
                        margin: 0;
                        padding: 0 16px;
                        color: #6a737d;
                    }}
                    table {{
                        border-collapse: collapse;
                        border-spacing: 0;
                        width: 100%;
                    }}
                    th, td {{
                        border: 1px solid #dfe2e5;
                        padding: 6px 13px;
                    }}
                    th {{
                        background-color: #f6f8fa;
                        font-weight: 600;
                    }}
                    ul, ol {{
                        padding-left: 30px;
                    }}
                </style>
            </head>
            <body>
            {html_content}
            </body>
            </html>
            """
            
            # Temporarily disable scroll sync to prevent interference during HTML rendering
            self.is_syncing_scroll = True
            
            self.text_browser.setHtml(styled_html)
            self.preview_browser.setHtml(styled_html)
            self.markdown_content = styled_html
            
            # Always restore scroll positions after HTML rendering
            # This prevents the preview from jumping to the top on every edit
            QTimer.singleShot(10, lambda: self.restore_scroll_position(editor_scrollbar, saved_editor_scroll))
            QTimer.singleShot(10, lambda: self.restore_scroll_position(preview_scrollbar, saved_preview_scroll))
            
            # Re-enable scroll sync after a longer delay to allow rendering to complete
            QTimer.singleShot(100, lambda: setattr(self, 'is_syncing_scroll', False))
            
        except Exception as e:
            error_html = f"<p><strong>Error rendering markdown:</strong></p><pre>{str(e)}</pre>"
            self.text_browser.setHtml(error_html)
            self.preview_browser.setHtml(error_html)
            self.is_syncing_scroll = False
    
    def restore_scroll_position(self, scrollbar, position):
        """Restore a scrollbar to a specific position"""
        self.is_syncing_scroll = True
        scrollbar.setValue(position)
        self.is_syncing_scroll = False
    
    def sync_editor_to_preview(self):
        """Synchronize preview scroll position when editor is scrolled"""
        if self.is_syncing_scroll:
            return
        
        self.is_syncing_scroll = True
        
        editor_scrollbar = self.text_editor.verticalScrollBar()
        preview_scrollbar = self.text_browser.verticalScrollBar()
        
        # Calculate scroll position as a ratio
        if editor_scrollbar.maximum() > 0:
            scroll_ratio = editor_scrollbar.value() / editor_scrollbar.maximum()
        else:
            scroll_ratio = 0
        
        # Apply the same ratio to preview scrollbar
        new_preview_position = int(scroll_ratio * preview_scrollbar.maximum())
        preview_scrollbar.setValue(new_preview_position)
        
        self.is_syncing_scroll = False
    
    def sync_preview_to_editor(self):
        """Synchronize editor scroll position when preview is scrolled"""
        if self.is_syncing_scroll:
            return
        
        self.is_syncing_scroll = True
        
        editor_scrollbar = self.text_editor.verticalScrollBar()
        preview_scrollbar = self.text_browser.verticalScrollBar()
        
        # Calculate scroll position as a ratio
        if preview_scrollbar.maximum() > 0:
            scroll_ratio = preview_scrollbar.value() / preview_scrollbar.maximum()
        else:
            scroll_ratio = 0
        
        # Apply the same ratio to editor scrollbar
        new_editor_position = int(scroll_ratio * editor_scrollbar.maximum())
        editor_scrollbar.setValue(new_editor_position)
        
        self.is_syncing_scroll = False
            
    def print_preview(self):
        """Show print preview dialog"""
        printer = QPrinter()
        preview_dialog = QPrintPreviewDialog(printer, self)
        preview_dialog.paintRequested.connect(self.print_page)
        preview_dialog.exec_()
        
    def print_document(self):
        """Print the markdown document"""
        printer = QPrinter()
        print_dialog = QPrintDialog(printer, self)
        
        if print_dialog.exec_() == QPrintDialog.Accepted:
            self.print_page(printer)
            
    def print_page(self, printer):
        """Print the page content"""
        # Use the preview browser for printing to get clean output
        self.preview_browser.print_(printer)
        
    def show_about(self):
        """Show about dialog"""
        QMessageBox.about(
            self,
            "About Markdown Reader",
            f"""
            <h3>Markdown Reader v{__version__}</h3>
            <p>A simple Python application for viewing and printing markdown files.</p>
            <p><strong>Features:</strong></p>
            <ul>
                <li>Open and edit markdown files</li>
                <li>Live preview with syntax highlighting</li>
                <li>Print support with preview</li>
                <li>Tabbed interface for editing and preview</li>
                <li>Synchronized scrolling between editor and preview</li>
            </ul>
            <p><strong>Built with:</strong> Python, PyQt5, and the markdown library</p>
            """
        )
        
    def closeEvent(self, event):
        """Handle application close event"""
        # You could add unsaved changes check here
        event.accept()

def main():
    """Main function to run the application"""
    app = QApplication(sys.argv)
    app.setApplicationName("Markdown Reader")
    app.setApplicationVersion(__version__)
    
    # Create and show the main window
    reader = MarkdownReader()
    reader.show()
    
    # If a file path is provided as command line argument, open it
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        if os.path.exists(file_path) and file_path.endswith(('.md', '.markdown', '.mdown', '.mkd')):
            try:
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()
                    reader.text_editor.setPlainText(content)
                    reader.current_file = file_path
                    reader.setWindowTitle(f"Markdown Reader - {os.path.basename(file_path)}")
                    reader.update_preview()
            except Exception as e:
                QMessageBox.critical(reader, "Error", f"Could not open file:\n{str(e)}")
    
    # Run the application
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
