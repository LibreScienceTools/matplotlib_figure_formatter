# Examples

This document provides practical examples demonstrating how to use the `matplotlib_figure_formatter` package in various scenarios.

## Table of Contents

- [Basic Examples](#basic-examples)
  - [Simple Line Plot](#simple-line-plot)
  - [Multiple Line Plot](#multiple-line-plot)
  - [Scatter Plot](#scatter-plot)
- [Subplot Examples](#subplot-examples)
  - [Basic Subplots](#basic-subplots)
  - [Grid of Subplots](#grid-of-subplots)
  - [Subplots with Different Scales](#subplots-with-different-scales)
- [Surface Plot Examples](#surface-plot-examples)
  - [Basic Surface Plot](#basic-surface-plot)
  - [Logarithmic Scale Surface Plot](#logarithmic-scale-surface-plot)
  - [Custom Colormap Usage](#custom-colormap-usage)
- [Advanced Examples](#advanced-examples)
  - [Combining Plot Types](#combining-plot-types)
  - [Publication-Ready Figure](#publication-ready-figure)
  - [Using Gaussian Function](#using-gaussian-function)
- [Customization Examples](#customization-examples)
  - [Changing Default Parameters](#changing-default-parameters)
  - [Custom Formatting Function](#custom-formatting-function)

---

## Basic Examples

### Simple Line Plot

Create a simple line plot with formatted styling.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot

# Create data
x = np.linspace(0, 2 * np.pi, 500)
y = np.sin(x)

# Create plot
fig = plt.figure(figsize=(8, 6))
plt.plot(x, y, label='sin(x)')
plt.xlabel('Angle (radians)')
plt.ylabel('sin(x)')
plt.title('Sine Function')

# Apply formatting
format_plot(fig)

plt.show()
```

**Result**: A sine wave with thick lines, large readable fonts, and consistent styling.

---

### Multiple Line Plot

Plot multiple lines with a legend.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot

# Create data
x = np.linspace(0, 2 * np.pi, 500)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) * np.cos(x)

# Create plot
fig = plt.figure(figsize=(8, 6))
plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='cos(x)')
plt.plot(x, y3, label='sin(x) * cos(x)')
plt.xlabel('Angle (radians)')
plt.ylabel('Value')
plt.title('Trigonometric Functions')
plt.legend()

# Apply formatting
format_plot(fig)

plt.show()
```

**Key Features**:
- All lines have consistent thickness (linewidth=3)
- Legend text is readable with bold Arial font
- All text elements use the same font styling

---

### Scatter Plot

Format a scatter plot.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot

# Create data
np.random.seed(42)
x = np.random.randn(100)
y = np.random.randn(100)
colors = np.random.rand(100)
sizes = 100 * np.random.rand(100)

# Create plot
fig = plt.figure(figsize=(8, 6))
scatter = plt.scatter(x, y, c=colors, s=sizes, alpha=0.7, label='Data Points')
plt.xlabel('X Values')
plt.ylabel('Y Values')
plt.title('Random Scatter Plot')
plt.colorbar(scatter, label='Color Value')

# Apply formatting
format_plot(fig)

plt.show()
```

**Note**: For scatter plots, the marker size is controlled by the `markersize` parameter in the module (default: 6), but individual point sizes in the scatter plot are determined by your data.

---

## Subplot Examples

### Basic Subplots

Create and format multiple subplots.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_subplot

# Create data
x = np.linspace(0, 10, 100)
y1 = x**2
y2 = x**3
y3 = np.exp(x)

# Create subplots
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

# Plot on each subplot
ax1.plot(x, y1, label='x^2')
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_title('Quadratic')

ax2.plot(x, y2, label='x^3', color='orange')
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Cubic')

ax3.plot(x, y3, label='e^x', color='green')
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.set_title('Exponential')

# Apply formatting to all subplots
format_subplot(fig)

plt.tight_layout()
plt.show()
```

**Result**: 
- Each subplot has consistent styling
- Automatic labels (a), (b), (c) in top-left corners
- All text elements use bold Arial font

---

### Grid of Subplots

Create a grid of subplots.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_subplot

# Create data
x = np.linspace(-5, 5, 100)

# Create 2x2 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Plot different functions on each subplot
functions = [
    ('Linear', lambda x: x),
    ('Quadratic', lambda x: x**2),
    ('Cubic', lambda x: x**3),
    ('Exponential', lambda x: np.exp(x/3))
]

for i, (title, func) in enumerate(functions):
    row = i // 2
    col = i % 2
    ax = axes[row, col]
    y = func(x)
    ax.plot(x, y, label=title)
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title(title)
    ax.legend()

# Apply formatting
format_subplot(fig)

plt.tight_layout()
plt.show()
```

---

### Subplots with Different Scales

Format subplots with different y-axis scales.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_subplot

# Create data
x = np.linspace(0.1, 10, 100)
y1 = x
y2 = x**2
y3 = x**3
y4 = np.log(x)

# Create subplots
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 10))

# Plot with different scales
ax1.plot(x, y1)
ax1.set_xlabel('x')
ax1.set_ylabel('y')
ax1.set_title('Linear')
ax1.set_yscale('linear')

ax2.plot(x, y2)
ax2.set_xlabel('x')
ax2.set_ylabel('y')
ax2.set_title('Quadratic')
ax2.set_yscale('linear')

ax3.plot(x, y3)
ax3.set_xlabel('x')
ax3.set_ylabel('y')
ax3.set_title('Cubic')
ax3.set_yscale('linear')

ax4.plot(x, y4)
ax4.set_xlabel('x')
ax4.set_ylabel('y')
ax4.set_title('Logarithmic')
ax4.set_yscale('linear')

# Apply formatting
format_subplot(fig)

plt.tight_layout()
plt.show()
```

---

## Surface Plot Examples

### Basic Surface Plot

Format a pcolormesh plot.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_surf_plot

# Create data
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(X) * np.cos(Y)

# Create plot
fig = plt.figure(figsize=(10, 8))
pcm = plt.pcolormesh(X, Y, Z, shading='auto')

# Apply formatting
format_surf_plot(fig, pcm, colorbar_label='Amplitude')

plt.xlabel('X Position')
plt.ylabel('Y Position')
plt.title('Surface Wave Pattern')

plt.show()
```

**Features**:
- Custom colormap with white at zero
- Formatted colorbar with consistent styling
- Thick borders and large fonts

---

### Logarithmic Scale Surface Plot

Format a surface plot with logarithmic scales.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_surf_plot

# Create logarithmic data
x = np.logspace(-1, 1, 100)  # 0.1 to 10
y = np.logspace(-1, 1, 100)  # 0.1 to 10
X, Y = np.meshgrid(x, y)
Z = X * Y

# Create plot
fig = plt.figure(figsize=(10, 8))
pcm = plt.pcolormesh(X, Y, Z, shading='auto')

# Apply formatting
format_surf_plot(fig, pcm, colorbar_label='Product (X*Y)')

# Set logarithmic scales
plt.xscale('log')
plt.yscale('log')

plt.xlabel('X (log scale)')
plt.ylabel('Y (log scale)')
plt.title('Product Surface (Logarithmic Scale)')

plt.show()
```

---

### Custom Colormap Usage

Use the custom colormap directly in your plots.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import get_jet_colormap

# Get the custom colormap
cmap = get_jet_colormap()

# Create data
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = np.exp(-(X**2 + Y**2))

# Create plot with custom colormap
fig = plt.figure(figsize=(10, 8))
pcm = plt.pcolormesh(X, Y, Z, cmap=cmap, shading='auto')
cbar = plt.colorbar(pcm, label='Intensity')

plt.xlabel('X Position')
plt.ylabel('Y Position')
plt.title('Gaussian Distribution with Custom Colormap')

# You can also manually apply some formatting
from figure_formatting import fontsize, linewidth
plt.xticks(fontsize=fontsize)
plt.yticks(fontsize=fontsize)
cbar.ax.tick_params(labelsize=fontsize)

plt.show()
```

**Note**: The custom colormap has white at the lowest value (index 0), which makes it ideal for visualizing data where zero or baseline values should be highlighted.

---

## Advanced Examples

### Combining Plot Types

Combine different plot types in subplots.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_subplot

# Create data
x = np.linspace(0, 10, 100)
y = np.linspace(0, 10, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(X) * np.cos(Y)

# Create subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Line plot on first subplot
line_data = np.sin(x) * np.exp(-x/5)
ax1.plot(x, line_data, label='Damped Sine')
ax1.set_xlabel('Time')
ax1.set_ylabel('Amplitude')
ax1.set_title('Line Plot')
ax1.legend()

# Surface plot on second subplot
pcm = ax2.pcolormesh(X, Y, Z, shading='auto')
cbar = fig.colorbar(pcm, ax=ax2, label='Value')
ax2.set_xlabel('X Position')
ax2.set_ylabel('Y Position')
ax2.set_title('Surface Plot')

# Apply formatting to all subplots
format_subplot(fig)

plt.tight_layout()
plt.show()
```

---

### Publication-Ready Figure

Create a publication-quality figure with multiple elements.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_subplot, gaussian

# Set figure size for publication (common journal sizes)
# A4 page: 8.27 x 11.69 inches
# Two-column figure: ~6.5 x 4 inches
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

# Create data using Gaussian function
x = np.linspace(-5, 5, 500)
y1 = gaussian(x, expectation_value=0, standarddeviation=1)
y2 = gaussian(x, expectation_value=2, standarddeviation=0.5)
y3 = gaussian(x, expectation_value=-2, standarddeviation=0.8)

# Plot on first subplot (single Gaussian)
ax1.plot(x, y1, label='μ=0, σ=1', color='blue')
ax1.plot(x, y2, label='μ=2, σ=0.5', color='red')
ax1.plot(x, y3, label='μ=-2, σ=0.8', color='green')
ax1.set_xlabel('x')
ax1.set_ylabel('Probability Density')
ax1.set_title('Gaussian Distributions')
ax1.legend()

# Plot on second subplot (sum of Gaussians)
y_sum = y1 + y2 + y3
ax2.plot(x, y_sum, label='Sum', color='purple')
ax2.plot(x, y1, '--', label='Component 1', color='blue', alpha=0.5)
ax2.plot(x, y2, '--', label='Component 2', color='red', alpha=0.5)
ax2.plot(x, y3, '--', label='Component 3', color='green', alpha=0.5)
ax2.set_xlabel('x')
ax2.set_ylabel('Probability Density')
ax2.set_title('Sum of Gaussians')
ax2.legend()

# Apply formatting
format_subplot(fig)

# Add overall title
fig.suptitle('Gaussian Distribution Analysis', fontsize=24, fontweight='bold', y=1.02)

plt.tight_layout()
plt.show()

# Save as high-resolution PDF for publication
fig.savefig('gaussian_analysis.pdf', dpi=300, bbox_inches='tight', format='pdf')
```

**Tips for Publication**:
- Use `fig.savefig()` with `dpi=300` or higher
- Set `bbox_inches='tight'` to include all elements
- For vector graphics, use PDF or SVG format
- Check journal requirements for figure sizes

---

### Using Gaussian Function

Demonstrates the Gaussian function from the package.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot, gaussian

# Create data
x = np.linspace(-5, 5, 500)

# Create multiple Gaussians with different parameters
fig = plt.figure(figsize=(10, 6))

# Standard normal distribution
plt.plot(x, gaussian(x, 0, 1), label='N(0,1)')

# Wide Gaussian
plt.plot(x, gaussian(x, 0, 2), label='N(0,2)')

# Narrow Gaussian
plt.plot(x, gaussian(x, 0, 0.5), label='N(0,0.5)')

# Offset Gaussians
plt.plot(x, gaussian(x, 2, 1), label='N(2,1)')
plt.plot(x, gaussian(x, -2, 1), label='N(-2,1)')

plt.xlabel('x')
plt.ylabel('Probability Density')
plt.title('Gaussian Distributions with Different Parameters')
plt.legend()

# Apply formatting
format_plot(fig)

plt.show()
```

---

## Customization Examples

### Changing Default Parameters

Modify the default parameters for a specific figure or globally.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot, linewidth, fontsize

# Option 1: Change globally for all subsequent formatting
linewidth = 4
fontsize = 24

fig1 = plt.figure(figsize=(8, 6))
plt.plot([1, 2, 3], [1, 4, 9])
plt.xlabel('X')
plt.ylabel('Y')
format_plot(fig1)

# Option 2: Change temporarily for one figure
# Save original values
original_linewidth = linewidth
original_fontsize = fontsize

# Change for this figure only
linewidth = 2
fontsize = 16

fig2 = plt.figure(figsize=(8, 6))
plt.plot([1, 2, 3], [1, 4, 9])
plt.xlabel('X')
plt.ylabel('Y')
format_plot(fig2)

# Restore original values
linewidth = original_linewidth
fontsize = original_fontsize

plt.show()
```

---

### Custom Formatting Function

Create your own formatting function based on the existing ones.

```python
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import FontProperties
from figure_formatting import major_width, major_length, linewidth

def my_custom_format(fig, use_times_new_roman=True):
    """
    Custom formatting function with different font.
    
    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure to format
    use_times_new_roman : bool
        If True, use Times New Roman font; otherwise use default
    """
    # Select font
    if use_times_new_roman:
        font_family = "Times New Roman"
    else:
        font_family = "Arial"
    
    font = FontProperties(family=font_family, size=18, weight='normal')
    font_label = FontProperties(family=font_family, size=12, weight='normal')
    
    ax = fig.gca()
    
    # Format labels
    xlab = ax.get_xlabel()
    ylab = ax.get_ylabel()
    ax.set_xlabel(xlab, fontproperties=font)
    ax.set_ylabel(ylab, fontproperties=font)
    
    # Format ticks
    plt.xticks(fontproperties=font)
    plt.yticks(fontproperties=font)
    
    # Format lines
    lines = ax.get_lines()
    for l in lines:
        l.set_linewidth(linewidth)
    
    # Format legend
    if ax.get_legend():
        ax.legend(prop=font_label)
    
    # Format spines
    for axis in ['top', 'bottom', 'left', 'right']:
        ax.spines[axis].set_linewidth(linewidth)
    
    # Format ticks
    ax.tick_params(axis='x', which='major', width=major_width, length=major_length)
    ax.tick_params(axis='y', which='major', width=major_width, length=major_length)
    ax.minorticks_on()

# Use the custom formatting function
fig = plt.figure(figsize=(8, 6))
plt.plot([1, 2, 3], [1, 4, 9], label='Quadratic')
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()

# Apply custom formatting
my_custom_format(fig, use_times_new_roman=True)

plt.show()
```

---

### Combining Formatting Approaches

Combine different formatting approaches for complex figures.

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_subplot, format_surf_plot

# Create complex figure with mixed plot types
fig = plt.figure(figsize=(16, 10))

# Add first subplot (line plot)
ax1 = plt.subplot(2, 2, 1)
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x), label='Sine')
ax1.set_xlabel('Time')
ax1.set_ylabel('Amplitude')
ax1.legend()

# Add second subplot (scatter plot)
ax2 = plt.subplot(2, 2, 2)
np.random.seed(42)
x = np.random.randn(50)
y = np.random.randn(50)
ax2.scatter(x, y, label='Data')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.legend()

# Add third subplot (surface plot)
ax3 = plt.subplot(2, 1, 2)
x = np.linspace(-5, 5, 50)
y = np.linspace(-5, 5, 50)
X, Y = np.meshgrid(x, y)
Z = np.sin(X) * np.cos(Y)
pcm = ax3.pcolormesh(X, Y, Z, shading='auto')
ax3.set_xlabel('X Position')
ax3.set_ylabel('Y Position')

# Format subplots 1 and 2 using format_subplot
# This will add (a) and (b) labels
format_subplot(fig)

# Now format the surface plot (subplot 3) separately
# First, we need to remove the label that format_subplot added
# Then apply surface formatting
format_surf_plot(fig, pcm, colorbar_label='Amplitude')

plt.tight_layout()
plt.show()
```

---

## Best Practices

### 1. Always Set Labels Before Formatting

The formatting functions use the existing labels (`get_xlabel()`, `get_ylabel()`), so make sure to set them before calling the formatting function:

```python
# Correct
fig = plt.figure()
plt.plot(x, y)
plt.xlabel('X')  # Set label first
plt.ylabel('Y')
format_plot(fig)  # Then format

# Also correct (using ax.set_xlabel)
fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_xlabel('X')
ax.set_ylabel('Y')
format_plot(fig)
```

### 2. Use Consistent Figure Sizes

For publication figures, use consistent sizes:

```python
# Single column: ~3.5 inches wide
fig = plt.figure(figsize=(3.5, 2.5))

# Two column: ~7 inches wide
fig = plt.figure(figsize=(7, 3.5))

# Full page: ~8.5 inches wide
fig = plt.figure(figsize=(8.5, 6))
```

### 3. Save High-Quality Figures

For publications, save figures in vector format:

```python
# PDF (best for most publications)
fig.savefig('figure.pdf', dpi=300, bbox_inches='tight')

# SVG (editable in vector graphics software)
fig.savefig('figure.svg', dpi=300, bbox_inches='tight')

# PNG (for web or if vector is not needed)
fig.savefig('figure.png', dpi=300, bbox_inches='tight')
```

### 4. Use `tight_layout()` for Complex Figures

```python
fig, axes = plt.subplots(2, 2)
# ... plotting code ...
format_subplot(fig)
plt.tight_layout()  # Adjust spacing between subplots
plt.show()
```

### 5. Combine with Matplotlib Styles

You can use matplotlib's built-in styles alongside this package:

```python
plt.style.use('seaborn-v0_8-whitegrid')
fig = plt.figure()
plt.plot(x, y)
format_plot(fig)  # Applies on top of the style
plt.show()
```
