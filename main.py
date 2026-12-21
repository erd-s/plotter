import random

from utils.plotter_interface.visualizer.visualized_plotter import VisualizedPlotter
from utils.plotter_interface.pen_plotter.pen_plotter import PenPlotter
from utils.plotter_interface.PlotterInterface import PlotterInterface
from projects.complete.letter_border import draw_letter_border
from projects.rectangles.rectangle import (
    draw_dashed_rectangle_with_origin,
    draw_rectangle_with_origin,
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
    plotter = VisualizedPlotter(
        clip_to_bounds=False,
        x_min=effective_x_start(),
        x_max=effective_x_end(),
        y_min=effective_y_start(),
        y_max=effective_y_end(),
    )

    setup_plotter(plotter)
    start_time = time.perf_counter()
    draw_dashed_rectangle_with_origin(
        plotter=plotter,
        origin_x=effective_x_start(),
        origin_y=effective_y_start(),
        height=2,
        width=4,
        space_between_lines=0.1,
        angle=random.randint(0, 90),
    )
    draw_rectangle_with_origin(
        plotter=plotter,
        origin_x=effective_x_start(),
        origin_y=effective_y_start(),
        height=effective_width(),
        width=effective_width(),
    )
    end_time = time.perf_counter()
    print(f"Time Elapsed: {end_time - start_time:0.2f} seconds.")

    tear_down_plotter(plotter)


# Press the green button in the gutter to run the script.
if __name__ == "__main__":
    run()
