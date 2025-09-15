#!/usr/bin/env python3
"""
Simple launcher script for the Markdown Reader application
"""

import sys
import os

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from markdown_reader import main
    main()
except ImportError as e:
    print("Error: Required dependencies not installed.")
    print("Please run: pip install -r requirements.txt")
    print(f"Detailed error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"Error running application: {e}")
    sys.exit(1)
