import random

from utils.plotter_interface.visualizer.visualized_plotter import VisualizedPlotter
from utils.plotter_interface.pen_plotter.pen_plotter import PenPlotter
from utils.plotter_interface.PlotterInterface import PlotterInterface
from projects.complete.dashed_rectangle_random_arrangement_object_grid import (
    DashedRectangleRandomArrangementObjectGrid,
)

import time
from utils.utils import (
    DOC_WIDTH,
    DOC_HEIGHT,
    center_x,
    center_y,
    effective_height,
    effective_width,
    effective_x_start,
    effective_x_end,
    effective_y_start,
    effective_y_end,
)


def setup_plotter(nd: PlotterInterface):
    nd.interactive()

    if not nd.connect():
        quit()

    print("Current Settings:")
    print(f'Page Size: {DOC_WIDTH}"w x {DOC_HEIGHT}"h')
    print(f"Center: {center_x()}, {center_y()}")
    print(f'Effective Size: {effective_width()}"w x {effective_height()}"h')


def tear_down_plotter(plotter):
    plotter.disconnect()


def run():
    plotter = PenPlotter(
        clip_to_bounds=False,
        x_min=effective_x_start(),
        x_max=effective_x_end(),
        y_min=effective_y_start(),
        y_max=effective_y_end(),
    )

    setup_plotter(plotter)
    start_time = time.perf_counter()

    random_angle = random.randint(35, 55)

    project = DashedRectangleRandomArrangementObjectGrid(
        grid_size_horizontal=7,
        grid_size_vertical=7,
        origin_x=effective_x_start(),
        origin_y=effective_y_start(),
        width=effective_width(),
        height=effective_height(),
        space_between_lines=0.06,
        angle=random_angle,
        margin=0,
        inset=0.015,
        draw_grid_lines=False,
    )
    project.draw_object_grid(plotter=plotter)

    end_time = time.perf_counter()
    print(f"Time Elapsed: {end_time - start_time:0.2f} seconds.")

    tear_down_plotter(plotter)


# Press the green button in the gutter to run the script.
if __name__ == "__main__":
    run()
