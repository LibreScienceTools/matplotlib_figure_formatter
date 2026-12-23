# Matplotlib Figure Formatter

A Python package for consistent, professional styling of matplotlib figures. This library provides predefined formatting functions to ensure your plots have a uniform, publication-ready appearance.

## Features

- **Consistent Styling**: Apply uniform formatting across all your matplotlib figures
- **Multiple Plot Types**: Support for regular plots, subplots, and surface/colormesh plots
- **Custom Colormaps**: Modified colormaps for better visualization (e.g., jet with white at zero)
- **Publication-Ready**: High-quality formatting suitable for academic papers and presentations
- **Easy Integration**: Simple functions that work with your existing matplotlib code

## Gallery

Here are some examples of plots formatted with this package:

### Simple Line Plot

![Simple Line Plot](docs/images/simple_line_plot.png)

*Two sine waves with consistent formatting, thick lines, and bold labels.*

### Multiple Subplots

![Subplot Example](docs/images/subplot_example.png)

*Multiple subplots with automatic labeling (a, b) and consistent styling across all.*

### Surface/Colormesh Plot

![Surface Plot](docs/images/surface_plot.png)

*2D surface plot with formatted colorbar, white at zero, and publication-quality styling.*

### Multiple Line Plot

![Multiple Lines](docs/images/multiple_lines.png)

*Multiple data series with legend, thick lines, and consistent font styling.*

### Gaussian Distribution

![Gaussian Distribution](docs/images/gaussian_distribution.png)

*Gaussian distributions with different parameters, formatted with bold Arial font.*

### Logarithmic Scale Surface Plot

![Logarithmic Surface](docs/images/logarithmic_surface.png)

*Surface plot with logarithmic scales on both axes, formatted colorbar, and professional appearance.*

## Installation

### Prerequisites

- Python 3.6+
- matplotlib
- numpy

### Installation Methods

#### Method 1: Using the PowerShell Install Script (Windows)

```powershell
# Run the install script from PowerShell
./install_package.ps1
```

This installs the package in editable mode, so changes to the source files are immediately available.

#### Method 2: Manual Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/matplotlib_figure_formatter.git
cd matplotlib_figure_formatter

# Install in editable mode
pip install -e .
```

#### Method 3: Direct Import

You can also import the module directly from the repository without installing:

```python
import sys
sys.path.append('/path/to/matplotlib_figure_formatter')
from figure_formatting import format_plot, format_subplot, format_surf_plot
```

## Quick Start

### Import the Module

```python
from figure_formatting import format_plot, format_subplot, format_surf_plot
```

### Format a Simple Plot

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot

# Create your plot
x = np.linspace(0, 4*np.pi, 1000)
y1 = np.sin(x)
y2 = np.sin(2*x)

fig = plt.figure(1)
plt.plot(x, y1, label='sin(x)')
plt.plot(x, y2, label='sin(2x)')
plt.xlabel('X Axis')
plt.ylabel('Y Axis')

# Apply formatting
format_plot(fig)

plt.show()
```

This will produce a plot similar to the **Simple Line Plot** shown in the gallery above.

### Format a Subplot

```python
from figure_formatting import format_subplot

# Create subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Plot on first subplot
ax1.plot(x, np.sin(x), label='sin(x)')
ax1.set_xlabel('X Axis')
ax1.set_ylabel('Y Axis')

# Plot on second subplot
ax2.plot(x, np.cos(x), label='cos(x)')
ax2.set_xlabel('X Axis')
ax2.set_ylabel('Y Axis')

# Apply formatting to all subplots
format_subplot(fig)

plt.tight_layout()
plt.show()
```

This will produce a plot similar to the **Multiple Subplots** example above.

### Format a Surface/Colormesh Plot

```python
from figure_formatting import format_surf_plot, get_jet_colormap

# Create data
diameter = np.logspace(0, 2, 100)
current = np.logspace(0, np.log10(96), 100)
zvalues = np.random.rand(100, 100)  # Replace with your data

# Create plot
fig = plt.figure(2, figsize=(8, 6), layout="constrained")
pcm = plt.pcolormesh(current, diameter, zvalues)

# Apply formatting
format_surf_plot(fig, pcm, colorbar_label='Z Values')

plt.xscale('log')
plt.yscale('log')
plt.xlabel('Current')
plt.ylabel('Diameter')
plt.show()
```

This will produce a plot similar to the **Logarithmic Scale Surface Plot** shown in the gallery.

## API Reference

### Default Styling Parameters

The package uses the following default parameters:

```python
linewidth = 3           # Width of plot lines
major_width = 3        # Width of major tick marks
minor_width = 1        # Width of minor tick marks
major_length = 9       # Length of major tick marks
minor_length = 4       # Length of minor tick marks
markersize = 6         # Size of markers
fontsize = 22          # Base font size
```

All text uses **Arial bold** font by default.

### Functions

#### `format_plot(fig, fontsize=22)`

Format a single-axes figure with consistent styling.

**Parameters:**
- `fig`: matplotlib.figure.Figure - The figure to format
- `fontsize`: int, optional - Base font size (default: 22)

**Applies:**
- Consistent font (Arial, bold) to all text elements
- Line width and marker size to all lines
- Tick parameters for both major and minor ticks
- Legend formatting
- Spine (border) styling

#### `format_subplot(fig)`

Format a figure containing multiple subplots.

**Parameters:**
- `fig`: matplotlib.figure.Figure - The figure containing subplots

**Returns:**
- `text_boxes`: list - List of text objects added (subplot labels a, b, c, ...)

**Applies:**
- All formatting from `format_plot` to each subplot
- Subplot labels (a, b, c, ...) in the top-left corner of each subplot
- Consistent styling across all subplots

#### `format_surf_plot(fig, pcm, colorbar_label='Z-Werte')`

Format a surface or colormesh plot with colorbar.

**Parameters:**
- `fig`: matplotlib.figure.Figure - The figure to format
- `pcm`: matplotlib.collections.QuadMesh or similar - The plot object (from pcolormesh, imshow, etc.)
- `colorbar_label`: str, optional - Label for the colorbar (default: 'Z-Werte')

**Applies:**
- Custom colormap (jet with white at zero)
- Colorbar formatting with consistent styling
- All formatting from `format_plot`

#### `get_jet_colormap()`

Get a modified jet colormap with white at the lowest value.

**Returns:**
- `ListedColormap`: Modified jet colormap with 256 colors, first color set to white

### Helper Functions

#### `gaussian(x, expectation_value, standarddeviation)`

Compute a Gaussian distribution.

**Parameters:**
- `x`: array-like - Input values
- `expectation_value`: float - Mean of the distribution
- `standarddeviation`: float - Standard deviation of the distribution

**Returns:**
- Gaussian probability density values

## Customization

### Changing Default Parameters

You can modify the default parameters by changing the module-level variables:

```python
from figure_formatting import linewidth, fontsize

# Change defaults before using formatting functions
linewidth = 2
fontsize = 18

# Then use format_plot, etc.
```

### Creating Custom Formatting Functions

Use the existing functions as templates to create your own formatting styles:

```python
def my_custom_format(fig):
    from matplotlib.font_manager import FontProperties
    
    # Custom font
    font = FontProperties(family="Times New Roman", size=16, weight='normal')
    
    ax = fig.gca()
    ax.set_xlabel(ax.get_xlabel(), fontproperties=font)
    ax.set_ylabel(ax.get_ylabel(), fontproperties=font)
    # ... add your custom styling
```

## Examples

See the [examples](docs/examples.md) for more detailed usage examples and patterns.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is open source and available under the [MIT License](LICENSE).

## Repository Structure

```
matplotlib_figure_formatter/
├── figure_formatting.py    # Main module with formatting functions
├── setup.py               # Package installation script
├── __init__.py            # Package initialization
├── install_package.ps1    # PowerShell installation script
├── generate_examples.py   # Script to generate example images
├── docs/                  # Documentation directory
│   ├── images/            # Generated example images
│   │   ├── simple_line_plot.png
│   │   ├── subplot_example.png
│   │   ├── surface_plot.png
│   │   ├── multiple_lines.png
│   │   ├── gaussian_distribution.png
│   │   └── logarithmic_surface.png
│   ├── README.md          # Documentation index
│   ├── examples.md        # Usage examples
│   └── api.md             # API reference
├── README.md              # This file
└── LICENSE                # License file
```
