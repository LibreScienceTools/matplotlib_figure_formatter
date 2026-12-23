# API Reference

This document provides detailed information about all functions and parameters available in the `matplotlib_figure_formatter` package.

## Table of Contents

- [Default Parameters](#default-parameters)
- [Main Functions](#main-functions)
  - [format_plot()](#format_plot)
  - [format_subplot()](#format_subplot)
  - [format_surf_plot()](#format_surf_plot)
- [Utility Functions](#utility-functions)
  - [get_jet_colormap()](#get_jet_colormap)
  - [gaussian()](#gaussian)

---

## Default Parameters

The package defines the following module-level constants that control the default appearance:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `linewidth` | int | 3 | Width of plot lines |
| `major_width` | int | 3 | Width of major tick marks |
| `minor_width` | int | 1 | Width of minor tick marks |
| `major_length` | int | 9 | Length of major tick marks |
| `minor_length` | int | 4 | Length of minor tick marks |
| `markersize` | int | 6 | Size of markers |
| `fontsize` | int | 22 | Base font size |

These can be modified before calling the formatting functions to customize the appearance:

```python
from figure_formatting import linewidth, fontsize

# Change defaults
linewidth = 4
fontsize = 24
```

---

## Main Functions

### format_plot()

Format a single-axes figure with consistent styling.

#### Signature

```python
def format_plot(fig, fontsize=22):
    """
    Apply consistent formatting to a matplotlib figure with a single axes.
    
    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure object to format
    fontsize : int, optional
        Base font size for all text elements (default: 22)
    """
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `fig` | Figure | Required | The matplotlib figure to format |
| `fontsize` | int | 22 | Base font size for all text elements |

#### What It Does

1. **Font Settings**: Applies Arial bold font to:
   - X and Y axis labels
   - X and Y tick labels
   - Legend text (at 54% of base fontsize)

2. **Line Styling**: 
   - Sets linewidth for all lines in the plot
   - Formats legend with consistent font

3. **Tick Parameters**:
   - Major ticks: width=3, length=9
   - Minor ticks: width=1, length=4
   - Enables minor ticks

4. **Spine Styling**:
   - Sets linewidth=3 for all spines (top, bottom, left, right)

#### Example

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot

# Create a simple plot
fig = plt.figure()
plt.plot([1, 2, 3], [1, 4, 9], label='Quadratic')
plt.xlabel('X Values')
plt.ylabel('Y Values')

# Apply formatting
format_plot(fig)

plt.show()
```

#### Before and After

**Before:**
- Default matplotlib styling
- Small font sizes
- Thin lines

**After:**
- Arial bold font, size 22
- Thick lines (width 3)
- Large, visible tick marks
- Consistent legend styling

---

### format_subplot()

Format a figure containing multiple subplots.

#### Signature

```python
def format_subplot(fig):
    """
    Apply consistent formatting to a figure with multiple subplots.
    
    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure object containing subplots
        
    Returns
    -------
    text_boxes : list
        List of text objects for subplot labels (a, b, c, ...)
    """
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `fig` | Figure | Required | The matplotlib figure with subplots |

#### Returns

- `text_boxes`: list of matplotlib.text.Text objects for the subplot labels

#### What It Does

1. **Applies all `format_plot()` styling to each subplot**
2. **Adds subplot labels**: Places (a), (b), (c), etc. in the top-left corner of each subplot
3. **Consistent styling**: Ensures all subplots have the same appearance
4. **Grid and legend**: Disables grid, enables legend with consistent formatting

#### Example

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_subplot

# Create subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Plot on each subplot
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x), label='Sine')
ax1.set_title('Sine Wave')
ax1.set_xlabel('X')
ax1.set_ylabel('sin(X)')

ax2.plot(x, np.cos(x), label='Cosine')
ax2.set_title('Cosine Wave')
ax2.set_xlabel('X')
ax2.set_ylabel('cos(X)')

# Apply formatting to all subplots
text_boxes = format_subplot(fig)

plt.tight_layout()
plt.show()
```

#### Customizing Subplot Labels

The function automatically labels subplots with lowercase letters (a, b, c, ...). You can access and modify these labels:

```python
text_boxes = format_subplot(fig)

# Change the first subplot label
text_boxes[0].set_text('(i)')
text_boxes[0].set_position((0.05, 0.9))  # Move position
```

---

### format_surf_plot()

Format a surface or colormesh plot with colorbar.

#### Signature

```python
def format_surf_plot(fig, pcm, colorbar_label='Z-Werte'):
    """
    Apply consistent formatting to a surface/colormesh plot.
    
    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure object to format
    pcm : matplotlib.collections.QuadMesh or similar
        The plot object (from pcolormesh, imshow, etc.)
    colorbar_label : str, optional
        Label for the colorbar (default: 'Z-Werte')
    """
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `fig` | Figure | Required | The matplotlib figure |
| `pcm` | QuadMesh, etc. | Required | The plot object from pcolormesh, imshow, etc. |
| `colorbar_label` | str | 'Z-Werte' | Label for the colorbar |

#### What It Does

1. **Applies custom colormap**: Uses `get_jet_colormap()` which is jet with white at zero
2. **Colorbar formatting**:
   - Consistent font styling
   - Tick parameters matching plot style
   - Spine (border) styling
3. **Applies all `format_plot()` styling** to the main axes
4. **Removes legend**: Automatically removes legend from surface plots (common use case)

#### Example

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_surf_plot

# Create data
x = np.linspace(0, 10, 100)
y = np.linspace(0, 10, 100)
X, Y = np.meshgrid(x, y)
Z = np.sin(X) * np.cos(Y)

# Create plot
fig = plt.figure(figsize=(8, 6))
pcm = plt.pcolormesh(X, Y, Z, shading='auto')

# Apply formatting
format_surf_plot(fig, pcm, colorbar_label='Amplitude')

plt.xlabel('X Position')
plt.ylabel('Y Position')
plt.show()
```

#### Logarithmic Scales

This function works well with logarithmic scales:

```python
# Create logarithmic data
diameter = np.logspace(0, 2, 100)
current = np.logspace(0, np.log10(96), 100)
zvalues = np.random.rand(100, 100)

fig = plt.figure(figsize=(8, 6))
pcm = plt.pcolormesh(current, diameter, zvalues)

format_surf_plot(fig, pcm)

plt.xscale('log')
plt.yscale('log')
plt.xlabel('Current (A)')
plt.ylabel('Diameter (mm)')
plt.show()
```

---

## Utility Functions

### get_jet_colormap()

Get a modified jet colormap with white at the lowest value.

#### Signature

```python
def get_jet_colormap():
    """
    Create a modified jet colormap with white at the lowest value.
    
    Returns
    -------
    ListedColormap
        Modified jet colormap with 256 colors
    """
```

#### Returns

- `ListedColormap`: A matplotlib colormap object

#### Description

This function creates a standard jet colormap (256 colors) and modifies the first color (corresponding to the lowest values in the data) to be white (RGBA: [1, 1, 1, 1]). This is useful for:

- Highlighting zero or baseline values
- Improving visibility of low-value data points
- Creating colormaps where "no signal" appears as white

#### Example

```python
from figure_formatting import get_jet_colormap
import matplotlib.pyplot as plt
import numpy as np

# Get the modified colormap
cmap = get_jet_colormap()

# Use it in a plot
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = np.exp(-(X**2 + Y**2))

fig = plt.figure()
pcm = plt.pcolormesh(X, Y, Z, cmap=cmap, shading='auto')
plt.colorbar(pcm, label='Intensity')
plt.show()
```

#### Colormap Characteristics

- Total colors: 256
- First color (index 0): White (#FFFFFF)
- Remaining colors: Standard jet colormap progression
- Color space: RGBA

---

### gaussian()

Compute a Gaussian (normal) distribution.

#### Signature

```python
def gaussian(x, expectation_value, standarddeviation):
    """
    Compute Gaussian distribution values.
    
    Parameters
    ----------
    x : array-like
        Input values (typically positions)
    expectation_value : float
        Mean of the distribution
    standarddeviation : float
        Standard deviation of the distribution
        
    Returns
    -------
    y : ndarray
        Gaussian probability density values
    """
```

#### Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `x` | array-like | Required | Input values |
| `expectation_value` | float | Required | Mean (center) of the distribution |
| `standarddeviation` | float | Required | Standard deviation (width) of the distribution |

#### Returns

- `y`: numpy.ndarray - Gaussian probability density values

#### Mathematical Formula

The function computes:

```
y = 1 / (σ * √(2π)) * exp(-0.5 * (x - μ)² / σ²)
```

Where:
- μ = expectation_value (mean)
- σ = standarddeviation

#### Example

```python
import numpy as np
from figure_formatting import gaussian
import matplotlib.pyplot as plt
from figure_formatting import format_plot

# Create Gaussian distribution
x = np.linspace(-5, 5, 100)
y = gaussian(x, expectation_value=0, standarddeviation=1)

# Plot
fig = plt.figure()
plt.plot(x, y, label='N(0,1)')
plt.xlabel('x')
plt.ylabel('Probability Density')
format_plot(fig)
plt.show()
```

#### Multiple Gaussians

```python
# Multiple Gaussians
fig = plt.figure()
for mu, sigma in [(0, 1), (2, 0.5), (-2, 0.8)]:
    y = gaussian(x, expectation_value=mu, standarddeviation=sigma)
    plt.plot(x, y, label=f'N({mu},{sigma})')

plt.xlabel('x')
plt.ylabel('Probability Density')
plt.legend()
format_plot(fig)
plt.show()
```

---

## Usage Patterns

### Complete Workflow Example

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import (
    format_plot, 
    format_subplot, 
    format_surf_plot,
    get_jet_colormap,
    gaussian
)

# Example 1: Simple line plot
x = np.linspace(0, 10, 100)
y = gaussian(x, expectation_value=5, standarddeviation=1)

fig1 = plt.figure(1)
plt.plot(x, y, label='Gaussian')
plt.xlabel('Position')
plt.ylabel('Intensity')
format_plot(fig1)

# Example 2: Multiple subplots
fig2, axes = plt.subplots(2, 2, figsize=(10, 8))
for i, ax in enumerate(axes.flat):
    ax.plot(x, gaussian(x, i, 1))
    ax.set_title(f'Gaussian {i}')
format_subplot(fig2)

# Example 3: Surface plot
X, Y = np.meshgrid(x, x)
Z = gaussian(X, 5, 1) * gaussian(Y, 5, 1)

fig3 = plt.figure(3)
pcm = plt.pcolormesh(X, Y, Z, shading='auto')
format_surf_plot(fig3, pcm, colorbar_label='Intensity')

plt.show()
```

### Custom Colormap Usage

```python
# Use the custom colormap directly
cmap = get_jet_colormap()

# Or apply it through format_surf_plot
fig = plt.figure()
pcm = plt.pcolormesh(X, Y, Z)
format_surf_plot(fig, pcm)  # Automatically uses the custom colormap
```
