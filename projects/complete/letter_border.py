from utils.plotter_interface import PlotterInterface
from projects.border.semicircle_border import draw_semicircle_border_simple
from projects.circles.circle import draw_circle_v2


def draw_letter_border(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    width: float,
    height: float,
):
    circle_radius = 0.175
    distance_from_edge = 0.15

    draw_semicircle_border_simple(
        plotter=plotter,
        origin_x=origin_x,
        origin_y=origin_y,
        width=width,
        height=height,
        radius=0.03,
    )

    draw_circle_v2(
        plotter=plotter,
        center_x=origin_x + (width / 2) - (circle_radius / 2),
        center_y=origin_y + height - circle_radius - distance_from_edge,
        radius=circle_radius,
    )
