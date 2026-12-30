from utils.plotter_interface import PlotterInterface
from projects.rectangles.rectangle import (
    draw_dashed_rectangle_with_origin,
    draw_rectangle_with_origin,
)
from projects.random_arrangement_object_grid import RandomArrangementObjectGrid
import random


class DashedRectangleRandomArrangementObjectGrid(RandomArrangementObjectGrid):
    space_between_lines: float
    angle: float

    def __init__(
        self,
        grid_size_horizontal: int,
        grid_size_vertical: int,
        origin_x: float,
        origin_y: float,
        width: float,
        height: float,
        space_between_lines: float,
        angle: float,
        margin: float = 0,
        inset: float = 0,
        draw_grid_lines: bool = False,
    ):
        super().__init__(
            grid_size_horizontal,
            grid_size_vertical,
            origin_x,
            origin_y,
            width,
            height,
            margin,
            inset,
            draw_grid_lines,
        )
        self.space_between_lines = space_between_lines
        self.angle = angle

    def object_logic(
        self,
        plotter: PlotterInterface,
        area_origin_x: float,
        area_origin_y: float,
        area_end_x: float,
        area_end_y: float,
    ):
        height = area_end_y - area_origin_y
        width = area_end_x - area_origin_x

        draw_dashed_rectangle_with_origin(
            plotter=plotter,
            origin_x=area_origin_x,
            origin_y=area_origin_y,
            height=height,
            width=width,
            space_between_lines=self.space_between_lines,
            angle=random.randint(30, 60),
        )

        # draw_rectangle_with_origin(plotter=plotter, origin_x=area_origin_x, origin_y=area_origin_y,height=height, width=width)
