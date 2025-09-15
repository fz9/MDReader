# Sample Markdown Document

Welcome to the **Markdown Reader** application! This is a sample document to demonstrate the various markdown features supported by the application.

## Table of Contents

- [Headers](#headers)
- [Text Formatting](#text-formatting)
- [Lists](#lists)
- [Links and Images](#links-and-images)
- [Code](#code)
- [Tables](#tables)
- [Blockquotes](#blockquotes)

## Headers

You can create headers of different levels:

# Header 1
## Header 2
### Header 3
#### Header 4
##### Header 5
###### Header 6

## Text Formatting

Here are examples of different text formatting options:

- **Bold text** using `**bold**`
- *Italic text* using `*italic*`
- ***Bold and italic*** using `***bold and italic***`
- ~~Strikethrough~~ using `~~strikethrough~~`
- `Inline code` using backticks

## Lists

### Unordered Lists

- First item
- Second item
  - Nested item
  - Another nested item
    - Deeply nested item
- Third item

### Ordered Lists

1. First numbered item
2. Second numbered item
   1. Nested numbered item
   2. Another nested numbered item
3. Third numbered item

### Task Lists

- [x] Completed task
- [ ] Incomplete task
- [x] Another completed task

## Links and Images

Here's a [link to Python.org](https://www.python.org/).

You can also use reference-style links like [this link][1].

[1]: https://www.github.com

## Code

### Inline Code

Use `print("Hello, World!")` to display text in Python.

### Code Blocks

```python
def fibonacci(n):
    """Generate Fibonacci sequence up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])
    
    return sequence

# Example usage
print(fibonacci(10))
```

```javascript
// JavaScript example
function calculateSum(numbers) {
    return numbers.reduce((sum, num) => sum + num, 0);
}

const numbers = [1, 2, 3, 4, 5];
console.log(calculateSum(numbers)); // Output: 15
```

## Tables

| Feature | Status | Priority |
|---------|--------|----------|
| File Opening | ✅ Complete | High |
| Markdown Rendering | ✅ Complete | High |
| Print Support | ✅ Complete | High |
| Syntax Highlighting | ✅ Complete | Medium |
| Dark Mode | ❌ Not Implemented | Low |

### Aligned Tables

| Left Aligned | Center Aligned | Right Aligned |
|:-------------|:--------------:|--------------:|
| Left         | Center         | Right         |
| Text         | Text           | Text          |

## Blockquotes

> This is a blockquote. It can contain multiple paragraphs and other markdown elements.
> 
> > This is a nested blockquote.
> 
> - Even lists work inside blockquotes
> - Like this one

## Mathematical Expressions

While not fully supported in basic markdown, you can write mathematical expressions:

E = mc²

The quadratic formula: x = (-b ± √(b²-4ac)) / 2a

## Horizontal Rules

You can create horizontal rules using three or more hyphens:

---

## Special Characters and Escaping

Sometimes you need to escape special characters:

\*This text is not italic\*

\[This is not a link\]

## Conclusion

This document demonstrates the various markdown features supported by the Markdown Reader application. You can:

1. **Edit** this content in the left pane
2. **View** the rendered result in the right pane
3. **Print** the document using the print functionality
4. **Save** your changes to keep them

Enjoy using the Markdown Reader!
