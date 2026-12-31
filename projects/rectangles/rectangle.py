from utils.plotter_interface import PlotterInterface
from math import radians, tan


def draw_rectangle_with_bounds(
    plotter: PlotterInterface,
    height: float,
    width: float,
    center_x: float,
    center_y: float,
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
):
    ax = center_x - (width * 0.5)
    ay = center_y - (height * 0.5)
    bx = ax
    by = center_y + (height * 0.5)
    cx = center_x + (width * 0.5)
    cy = by
    dx = cx
    dy = ay

    points = []
    out_of_bounds = False

    if ax < x_min:
        ax = x_min
        out_of_bounds = True
    if ay < y_min:
        ay = y_min
        out_of_bounds = True

    points.append([ax, ay])

    if bx < x_min:
        bx = x_min
        out_of_bounds = True
    if by > y_max:
        by = y_max
        out_of_bounds = True

    points.append([bx, by])

    if cx > x_max:
        cx = x_max
        out_of_bounds = True
    if cy > y_max:
        cy = y_max
        out_of_bounds = True

    points.append([cx, cy])

    if dx > x_max:
        dx = x_max
        out_of_bounds = True
    if dy < y_min:
        dy = y_min
        out_of_bounds = True
    points.append([dx, dy])

    if ax < x_min:
        ax = x_min
        out_of_bounds = True
    if ay < y_min:
        ay = y_min
        out_of_bounds = True

    points.append([ax, ay])

    if not out_of_bounds:
        plotter.draw_path(points)
    else:
        for i, point in enumerate(points):
            if i + 1 == len(points):
                continue
            xs = point[0]
            ys = point[1]
            xe = points[i + 1][0]
            ye = points[i + 1][1]

            if xs == xe == x_min or xs == xe == x_max:
                continue

            if ys == ye == y_min or ys == ye == y_max:
                continue

            plotter.moveto(xs, ys)
            plotter.lineto(xe, ye)


def draw_rectangle(
    plotter: PlotterInterface,
    height: float,
    width: float,
    center_x: float,
    center_y: float,
):
    ax = center_x - (width * 0.5)
    ay = center_y - (height * 0.5)
    bx = ax
    by = center_y + (height * 0.5)
    cx = center_x + (width * 0.5)
    cy = by
    dx = cx
    dy = ay
    points = [[ax, ay], [bx, by], [cx, cy], [dx, dy], [ax, ay]]
    plotter.draw_path(points)


def draw_rectangle_with_origin(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    height: float,
    width: float,
):
    ax = origin_x
    ay = origin_y
    bx = ax
    by = origin_y + height
    cx = origin_x + width
    cy = by
    dx = cx
    dy = ay
    points = [[ax, ay], [bx, by], [cx, cy], [dx, dy], [ax, ay]]
    plotter.draw_path(points)


def rectangle_path(
    height: float,
    width: float,
    center_x: float,
    center_y: float,
):
    ax = center_x - (width * 0.5)
    ay = center_y - (height * 0.5)
    bx = ax
    by = center_y + (height * 0.5)
    cx = center_x + (width * 0.5)
    cy = by
    dx = cx
    dy = ay

    points = [[ax, ay], [bx, by], [cx, cy], [dx, dy], [ax, ay]]
    return points


def draw_filled_rectangle_with_origin(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    height: float,
    width: float,
    pen_width_mm: float,
):
    pen_width_in = (pen_width_mm * 0.039) * 0.7
    iterations = int(height / (pen_width_in * 2)) + 1

    for i in range(iterations):
        ax = origin_x + (i * pen_width_in)
        ay = origin_y + (i * pen_width_in)
        bx = ax
        by = origin_y + height - (i * pen_width_in)
        cx = origin_x + width - (i * pen_width_in)
        cy = by
        dx = cx
        dy = ay
        points = [[ax, ay], [bx, by], [cx, cy], [dx, dy], [ax, ay]]
        plotter.draw_path(points)


def draw_expanding_rectangle_with_origin(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    height: float,
    width: float,
    pen_width_mm: float,
):
    pen_width_in = (pen_width_mm * 0.039) * 0.7
    center_x = origin_x + (width / 2)
    center_y = origin_y + (height / 2)
    aspect_ratio = height / width

    current_width = pen_width_in
    current_height = pen_width_in
    i = 0

    while current_height <= height:
        i += 0.4
        current_height += (pen_width_in / 12) * i * aspect_ratio
        current_width += (pen_width_in / 12) * i
        if current_height < pen_width_in or current_width < pen_width_in:
            current_height = pen_width_in * aspect_ratio
            current_width = pen_width_in

        draw_rectangle(
            plotter=plotter,
            height=current_height,
            width=current_width,
            center_x=center_x,
            center_y=center_y,
        )


def draw_dashed_rectangle_with_origin(
    plotter: PlotterInterface,
    origin_x: float,
    origin_y: float,
    height: float,
    width: float,
    space_between_lines: float,
    angle=0,
):
    number_of_iterations = int(width / space_between_lines)
    actual_space_between_lines = width / (number_of_iterations)

    radian = radians(angle)

    y_distance_between_lines = tan(radian) * actual_space_between_lines

    for i in range(number_of_iterations):
        x_start = origin_x + (i * actual_space_between_lines)
        y_start = origin_y
        x_end = origin_x + (i * actual_space_between_lines) if angle == 0 else origin_x
        y_end = (
            origin_y + (i * y_distance_between_lines)
            if angle > 0
            else origin_y + height
        )

        if y_end > (origin_y + height):
            opp_length = tan(radians(90 + angle)) * height
            y_end = origin_y + height
            x_end = x_start + opp_length

        plotter.moveto(x_start, y_start)
        plotter.lineto(x_end, y_end)

    if angle != 0:
        number_of_vertical_iterations = int(height / y_distance_between_lines) + 1
        actual_y_distance_between_lines = height / number_of_vertical_iterations

        for i in range(number_of_vertical_iterations):
            x_start = origin_x + width
            y_start = origin_y + (i * actual_y_distance_between_lines)

            x_end = origin_x
            y_end = (
                origin_y
                + (y_distance_between_lines * number_of_iterations)
                + (i * actual_y_distance_between_lines)
            )

            origin_y_end = origin_y + height
            if y_end > origin_y_end:
                adj_length = origin_y + height - y_start
                opp_length = tan(radians(90 - angle)) * adj_length

                x_delta = width - opp_length
                y_end = origin_y_end
                x_end = origin_x + x_delta

            plotter.moveto(x_start, y_start)
            plotter.lineto(x_end, y_end)
