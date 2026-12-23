# Documentation for matplotlib_figure_formatter

Welcome to the documentation for the **matplotlib_figure_formatter** package!

## Overview

This package provides consistent, professional styling for matplotlib figures. It's designed to help you create publication-ready plots with minimal effort, ensuring a uniform appearance across all your figures.

## Quick Navigation

| Section | Description | File |
|---------|-------------|------|
| [API Reference](api.md) | Detailed documentation for all functions and parameters | `docs/api.md` |
| [Examples](examples.md) | Practical usage examples for various scenarios | `docs/examples.md` |

## Getting Started

### Installation

See the [main README](../README.md#installation) for installation instructions.

### Basic Usage

```python
import matplotlib.pyplot as plt
import numpy as np
from figure_formatting import format_plot

# Create your plot
fig = plt.figure()
plt.plot([1, 2, 3], [1, 4, 9])
plt.xlabel('X')
plt.ylabel('Y')

# Apply formatting
format_plot(fig)

plt.show()
```

## Documentation Structure

### API Reference (`api.md`)

The [API Reference](api.md) provides comprehensive documentation for:

- **Default Parameters**: Module-level constants that control appearance
- **Main Functions**:
  - `format_plot()` - Format single-axes figures
  - `format_subplot()` - Format figures with multiple subplots
  - `format_surf_plot()` - Format surface/colormesh plots
- **Utility Functions**:
  - `get_jet_colormap()` - Get custom colormap with white at zero
  - `gaussian()` - Compute Gaussian distribution

Each function includes:
- Complete signature
- Parameter descriptions
- Return values
- Usage examples
- What the function does

### Examples (`examples.md`)

The [Examples](examples.md) document contains:

- **Basic Examples**: Simple line plots, multiple line plots, scatter plots
- **Subplot Examples**: Working with multiple subplots in various configurations
- **Surface Plot Examples**: Formatting 2D surface and colormesh plots
- **Advanced Examples**: Complex figures, publication-ready outputs
- **Customization Examples**: Changing defaults, creating custom formatting functions

## Key Features

1. **Consistent Styling**: All your plots will have the same professional appearance
2. **Easy to Use**: Simple function calls to format your figures
3. **Flexible**: Works with various plot types (line, scatter, surface, subplots)
4. **Customizable**: Modify default parameters or create custom formatting functions
5. **Publication-Ready**: High-quality formatting suitable for academic papers

## Function Summary

| Function | Purpose | Best For |
|----------|---------|----------|
| `format_plot(fig)` | Format a single plot | Simple figures, line plots, scatter plots |
| `format_subplot(fig)` | Format multiple subplots | Figures with multiple axes |
| `format_surf_plot(fig, pcm)` | Format surface/colormesh | 2D data visualization, heatmaps |
| `get_jet_colormap()` | Get custom colormap | Surface plots where zero should be white |
| `gaussian(x, mu, sigma)` | Compute Gaussian | Statistical plots, data fitting |

## Default Styling

The package uses the following default parameters:

| Parameter | Value | Description |
|-----------|-------|-------------|
| `linewidth` | 3 | Width of plot lines |
| `major_width` | 3 | Width of major tick marks |
| `minor_width` | 1 | Width of minor tick marks |
| `major_length` | 9 | Length of major tick marks |
| `minor_length` | 4 | Length of minor tick marks |
| `markersize` | 6 | Size of markers |
| `fontsize` | 22 | Base font size |

All text uses **Arial bold** font.

## Usage Tips

1. **Always set labels before formatting**: The formatting functions use existing labels
2. **Use `tight_layout()` for complex figures**: Helps with spacing between subplots
3. **Save in vector format for publications**: Use PDF or SVG for highest quality
4. **Combine with matplotlib styles**: Use alongside built-in styles if needed

## Contributing to Documentation

If you find any issues with the documentation or would like to add examples, please:

1. Check if your question is already answered in the examples
2. Look at the API reference for function details
3. Submit an issue or pull request with your suggested improvements

## Next Steps

- [Read the API Reference](api.md) for detailed function documentation
- [Browse Examples](examples.md) for practical usage patterns
- [View the main README](../README.md) for installation and quick start
