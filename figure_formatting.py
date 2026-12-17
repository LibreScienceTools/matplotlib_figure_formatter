import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FormatStrFormatter,LogFormatter, MultipleLocator, AutoMinorLocator, FixedLocator, FixedFormatter, MaxNLocator, LogLocator
from matplotlib.colors import LogNorm
from matplotlib.font_manager import FontProperties

from matplotlib import cm
from matplotlib.colors import ListedColormap

from matplotlib.ticker import ScalarFormatter
import string


linewidth = 3

major_width = 3
minor_width = 1
major_length = 9
minor_length = 4
markersize = 6
fontsize = 22


def gaussian(x, expectation_value, standarddeviation):
    
    return 1 / (standarddeviation * (2 * np.pi) ** 0.5) * np.exp(-0.5 * (x - expectation_value) ** 2 / standarddeviation ** 2)


def format_plot(fig, fontsize=22):
    


    font = FontProperties(family="Arial", size=fontsize, weight = 'bold')
    font_label = FontProperties(family="Arial", size=0.54*fontsize, weight = 'bold')

    ax = fig.gca()
    xlab = ax.get_xlabel()
    ylab = ax.get_ylabel()
    ax.set_xlabel(xlab, fontproperties=font)
    ax.set_ylabel(ylab,fontproperties=font)
    plt.xticks(fontproperties=font)
    plt.yticks(fontproperties=font)
    for axis in ['top','bottom','left','right']:
        ax.spines[axis].set_linewidth(linewidth)
    ax.legend(prop=font_label)
    lines = ax.get_lines()
    [l.set_linewidth(linewidth) for l in lines]
    
    ax.tick_params(axis='x', which='minor', length=minor_length, width=minor_width)
    ax.tick_params(axis='y', which='minor', length=minor_length, width=minor_width)

    ax.yaxis.set_tick_params(width=major_width, length=major_length)
    ax.xaxis.set_tick_params(width=major_width, length=major_length)

    ax.tick_params(which='minor', length=minor_length, width=minor_width)

  
    ax.minorticks_on()

def format_subplot(fig):
    font = FontProperties(family="Arial", size=fontsize, weight = 'bold')
    #font_label = FontProperties(family="Arial", size=fontsize_label, weight = 'bold')
    font_label = FontProperties(family="Arial", size=0.54*fontsize, weight = 'bold')
    text_boxes = []
    labels = string.ascii_lowercase
    for ax, lab in zip(fig.axes, labels):
        # Example formatting
        for line in ax.get_lines():
            line.set_linewidth(linewidth)
            line.set_markersize(markersize)
        
        for label in ax.get_xticklabels():

            label.set_fontproperties(font)
            #label.set_fontsize(fontsize)
        
        for label in ax.get_yticklabels():

            label.set_fontproperties(font)

        
        
        texts = ax.text(
             0.02, 0.95,
            f"({lab})",
            transform=ax.transAxes,
            va='top',
            ha='left',
            fontproperties=font
                )
        text_boxes.append(texts)
        
        ax.legend(loc="best", prop=font_label)
            # Axis settings
       
        ax.tick_params(width=major_width,direction='out', length=major_length)
        
        for axis in ['top','bottom','left','right']:
            ax.spines[axis].set_linewidth(linewidth)

        # ax.tick_params(axis='x', which='minor', length=6, width=1)
        # ax.tick_params(axis='y', which='minor', length=6, width=1)
        ax.minorticks_on()
        ax.tick_params(which='minor', length=minor_length, width=minor_width)

        ax.grid(False)
        xlab = ax.get_xlabel()
        ylab = ax.get_ylabel()
        ax.set_xlabel(xlab,fontproperties=font)
        ax.set_ylabel(ylab,fontproperties=font)

    return text_boxes
        


def get_jet_colormap():
 
    jet = cm.get_cmap('jet', 256)  # 256 colors
    jet_colors = jet(np.linspace(0, 1, 256))

    # Modify the first color (corresponding to lowest value) to white
    jet_colors[0] = [1, 1, 1, 1]  # RGBA for white

    # Create a new colormap from the modified array
    return ListedColormap(jet_colors)

def format_surf_plot(fig, pcm, colorbar_label='Z-Werte' ):
    font = FontProperties(family="Arial", size=fontsize, weight = 'bold')
    
    #fontsize = 22
    #linewidth = 3
    # width = 3
    # length = 9
    ax = fig.gca()

    jet = cm.get_cmap('jet', 256)  # 256 colors
    jet_colors = jet(np.linspace(0, 1, 256))

    # Modify the first color (corresponding to lowest value) to white
    jet_colors[0] = [1, 1, 1, 1]  # RGBA for white

    # Create a new colormap from the modified array
    jet_white = ListedColormap(jet_colors)
    pcm.set_cmap(jet_white)
    cbar = fig.colorbar(pcm, ax=ax, label=colorbar_label)
    cbar.ax.tick_params(width=major_width, length=major_length, labelsize = fontsize, direction="inout")
    cbar.set_label(colorbar_label, fontproperties=font)
    for label in cbar.ax.get_yticklabels():  # oder get_xticklabels() je nach Orientierung
        label.set_fontproperties(font)


    for spine in cbar.ax.spines.values():
        spine.set_linewidth(linewidth)
    xlab = ax.get_xlabel()
    ylab = ax.get_ylabel()
    ax.tick_params(axis='y', labelleft=True)  # Must be True to show labels



    # ax.xaxis.set_major_formatter(LogFormatter())
    # ax.yaxis.set_major_formatter(LogFormatter())
    

    ax.set_xlabel(xlab, fontproperties=font)
    ax.set_ylabel(ylab, fontproperties=font)
    
    plt.xticks( fontproperties=font)
    
    plt.yticks( fontproperties=font)
    
    for axis in ['top','bottom','left','right']:
        ax.spines[axis].set_linewidth(linewidth)
        

    ax.legend(prop=font, loc='best')
    lines = ax.get_lines()
    [l.set_linewidth(linewidth) for l in lines]
  

    #ax.set_xscale('log')
    #ax.set_yscale('log')
 
    # ax.yaxis.set_major_locator(LogLocator(base=2))
    # ax.yaxis.set_major_formatter(LogFormatter(base=2))
    # ax.yaxis.set_minor_locator(LogLocator(base=2))
    # ax.yaxis.set_minor_formatter(LogFormatter(base=2))
  
    ax.tick_params(axis='x', which='minor', length=minor_length, width=minor_width)
    ax.tick_params(axis='y', which='minor', length=minor_length, width=minor_width)
    ax.xaxis.set_tick_params(width=major_width, length=major_length)
    ax.yaxis.set_tick_params(width=major_width, length=major_length)
    # ax.xaxis.set_major_locator(MaxNLocator(integer=True))  # ganze Zahlen als Ticks
    # ax.yaxis.set_major_locator(MaxNLocator(integer=True))  # ganze Zahlen als Ticks
    ax.legend().remove()
    
def main():
    
    x = np.linspace(0, 4*np.pi, 1000)
    y1 = np.sin(x)
    y2 = np.sin(2*x)
    fig = plt.figure(1)
    
    
    plt.plot(x,y1)
    plt.plot(x,y2)
    format_plot(fig)
    plt.show()
    print("Testing")
    

    diameter = np.logspace(0,2, 100)
    current = np.logspace(0,np.log10(96),100)
    zvalues = np.zeros((diameter.shape[0], current.shape[0]))
    fig = plt.figure(2, figsize=(8,6), layout="constrained")

    pcm = plt.pcolormesh(current, diameter, zvalues)  # auto adjusts for sizes
    format_surf_plot(fig, pcm)
    plt.yscale('log')
    plt.xscale('log')
    plt.show()
        



if __name__ == '__main__':
    main()