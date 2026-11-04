from utils.plotter_interface import PlotterInterface
from projects.circles.circle_lines import (
    draw_lined_circle_bottom_half,
    draw_lined_circle_top_half,
)
from projects.circles.semicircle import semicircle_path


def draw_semicircle_border(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    width: float,
    height: float,
    radius: float,
):
    diameter = radius * 2
    semicircle_line_interval = radius / 8
    horizontal_iterations = round(width / diameter)
    vertical_iterations = round(height / diameter)
    end_x = origin_x + width
    end_y = origin_y + height

    # draw top
    for i in range(horizontal_iterations):
        x = origin_x + (i * diameter)
        y = origin_y
        draw_lined_circle_top_half(
            plotter=plotter,
            center_x=x + radius,
            center_y=y + radius,
            radius=radius,
            line_interval=semicircle_line_interval,
        )
        if i != horizontal_iterations - 1:
            draw_lined_circle_bottom_half(
                plotter=plotter,
                center_x=x + diameter,
                center_y=y + radius,
                radius=radius,
                line_interval=semicircle_line_interval,
            )

    # draw right
    for i in range(vertical_iterations):
        x = end_x
        y = origin_y + (i * diameter)

        draw_lined_circle_bottom_half(
            plotter=plotter,
            center_x=x - radius,
            center_y=y + radius,
            radius=radius,
            line_interval=semicircle_line_interval,
            angle=-90,
        )
        if i != vertical_iterations - 1:
            draw_lined_circle_top_half(
                plotter=plotter,
                center_x=x - radius,
                center_y=y + diameter,
                radius=radius,
                line_interval=semicircle_line_interval,
                angle=-90,
            )

    # draw bottom
    for i in range(horizontal_iterations):
        x = origin_x + (i * diameter)
        y = end_y
        draw_lined_circle_bottom_half(
            plotter=plotter,
            center_x=x + radius,
            center_y=y - radius,
            radius=radius,
            line_interval=semicircle_line_interval,
        )

        if i != horizontal_iterations - 1:
            draw_lined_circle_top_half(
                plotter=plotter,
                center_x=x + diameter,
                center_y=y - radius,
                radius=radius,
                line_interval=semicircle_line_interval,
            )

    # draw left
    for i in range(vertical_iterations):
        x = origin_x
        y = origin_y + (i * diameter)
        draw_lined_circle_top_half(
            plotter=plotter,
            center_x=x + radius,
            center_y=y + radius,
            radius=radius,
            line_interval=semicircle_line_interval,
            angle=-90,
        )
        if i != vertical_iterations - 1:
            draw_lined_circle_bottom_half(
                plotter=plotter,
                center_x=x + radius,
                center_y=y + diameter,
                radius=radius,
                line_interval=semicircle_line_interval,
                angle=-90,
            )


def draw_semicircle_border_simple(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    width: float,
    height: float,
    radius: float,
):
    diameter = radius * 2
    horizontal_iterations = round(width / diameter)
    if horizontal_iterations % 2 == 0:
        horizontal_iterations += 1

    actual_radius = width / horizontal_iterations / 2
    actual_diameter = actual_radius * 2

    vertical_iterations = round(height / actual_diameter)
    if vertical_iterations % 2 == 0:
        vertical_iterations += 1

    end_x = origin_x + width
    end_y = origin_y + height

    wave_paths = []

    # draw top
    for i in range(horizontal_iterations):
        x = origin_x + (i * actual_diameter) + actual_radius
        y = origin_y + radius
        path = semicircle_path(
            origin_x=x,
            origin_y=y,
            radius=actual_radius,
            rotation=-90 if i % 2 == 0 else 90,
        )
        for point in path:
            wave_paths.append(point)

    # draw right
    actual_vertical_radius = height / vertical_iterations / 2
    actual_vertical_diameter = actual_vertical_radius * 2
    for i in range(vertical_iterations):
        x = end_x
        y = origin_y + (i * actual_vertical_diameter)
        path = semicircle_path(
            origin_x=x - actual_vertical_radius,
            origin_y=y + actual_vertical_radius,
            radius=actual_vertical_radius,
            rotation=0 if i % 2 == 0 else -180,
        )
        for point in path:
            wave_paths.append(point)

    # draw bottom
    bottom_paths = []
    for i in range(horizontal_iterations):
        x = origin_x + (i * actual_diameter)
        bottom_path = semicircle_path(
            origin_x=x + actual_vertical_radius,
            origin_y=end_y - actual_vertical_radius,
            radius=actual_vertical_radius,
            rotation=90 if i % 2 == 0 else -90,
        )
        bottom_paths.insert(0, reversed(bottom_path))

    for path in bottom_paths:
        for point in path:
            wave_paths.append(point)

    # draw left
    left_paths = []

    for i in range(vertical_iterations):
        x = origin_x
        y = origin_y + (i * actual_vertical_diameter)
        path = semicircle_path(
            origin_x=x + actual_vertical_radius,
            origin_y=y + actual_vertical_radius,
            radius=actual_vertical_radius,
            rotation=-180 if i % 2 == 0 else 0,
        )
        left_paths.insert(0, reversed(path))

    for path in left_paths:
        for point in path:
            wave_paths.append(point)

    plotter.draw_path(wave_paths)


def draw_semicircle_border_sides_only(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    width: float,
    height: float,
):
    height_to_radius_ratio = 40
    radius = height / height_to_radius_ratio
    diameter = radius * 2
    number_of_iterations = int(height_to_radius_ratio / 2)
    semicircle_line_interval = radius / 8
    end_x = origin_x + width

    # draw right
    for i in range(number_of_iterations):
        x = end_x
        y = origin_y + (i * diameter)

        draw_lined_circle_bottom_half(
            plotter=plotter,
            center_x=x - radius,
            center_y=y + radius,
            radius=radius,
            line_interval=semicircle_line_interval,
            angle=-90,
        )
        if i != number_of_iterations - 1:
            draw_lined_circle_top_half(
                plotter=plotter,
                center_x=x - radius,
                center_y=y + diameter,
                radius=radius,
                line_interval=semicircle_line_interval,
                angle=-90,
            )

    # draw left
    for i in range(number_of_iterations):
        x = origin_x
        y = origin_y + (i * diameter)
        draw_lined_circle_top_half(
            plotter=plotter,
            center_x=x + radius,
            center_y=y + radius,
            radius=radius,
            line_interval=semicircle_line_interval,
            angle=-90,
        )
        if i != number_of_iterations - 1:
            draw_lined_circle_bottom_half(
                plotter=plotter,
                center_x=x + radius,
                center_y=y + diameter,
                radius=radius,
                line_interval=semicircle_line_interval,
                angle=-90,
            )
