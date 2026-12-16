
import os
import matplotlib.pyplot as plt


def export_chart(
    fig,
    chart_name,
    output_dir="reports/charts"
):
    """
    Export a Matplotlib figure as a PNG image.

    Parameters:
        fig: Matplotlib figure object
        chart_name: Name of the exported chart
        output_dir: Folder where charts are saved

    Returns:
        Full path of the exported chart
    """

    try:
        # Create chart folder if it does not exist
        os.makedirs(output_dir, exist_ok=True)

        # Create PNG file path
        chart_path = os.path.join(
            output_dir,
            f"{chart_name}.png"
        )

        # Save chart as high-quality PNG
        fig.savefig(
            chart_path,
            dpi=300,
            bbox_inches="tight",
            facecolor="white"
        )

        # Close figure to release memory
        plt.close(fig)

        return chart_path

    except Exception as e:
        raise RuntimeError(
            f"Chart export failed: {str(e)}"
        )


def export_multiple_charts(
    figures,
    output_dir="reports/charts"
):
    """
    Export multiple Matplotlib figures.

    Parameters:
        figures: Dictionary containing chart names and figures

    Returns:
        Dictionary containing chart names and saved paths
    """

    chart_paths = {}

    for chart_name, fig in figures.items():

        path = export_chart(
            fig,
            chart_name,
            output_dir
        )

        chart_paths[chart_name] = path

    return chart_paths


def clear_old_charts(
    output_dir="reports/charts"
):
    """
    Remove previously exported PNG charts.
    """

    if not os.path.exists(output_dir):
        return

    for file in os.listdir(output_dir):

        if file.lower().endswith(".png"):

            file_path = os.path.join(
                output_dir,
                file
            )

            os.remove(file_path)
