import random

from utils.plotter_interface import PlotterInterface
from projects.grid import draw_grid_v3
from projects.rectangles.rectangle import draw_rectangle_with_origin


class RandomArrangementObjectGrid:
    square_center_x: float
    square_center_y: float
    square_width: float
    square_height: float
    square_start_x: float
    square_end_x: float
    square_start_y: float
    square_end_y: float
    grid_size_horizontal: int
    grid_size_vertical: int
    origin_x: float
    origin_y: float
    width: float
    height: float
    inset: float
    current_index: int = 0
    current_row: int = 0
    current_column: int = 0
    draw_grid_lines: bool

    def __init__(
        self,
        grid_size_horizontal: int,
        grid_size_vertical: int,
        origin_x: float,
        origin_y: float,
        width: float,
        height: float,
        margin: float = 0,
        inset: float = 0,
        draw_grid_lines: bool = False,
    ):
        self.grid_size_horizontal = grid_size_horizontal
        self.grid_size_vertical = grid_size_vertical
        self.origin_x = origin_x + margin
        self.origin_y = origin_y + margin
        self.width = width - (margin * 2)
        self.height = height - (margin * 2)
        self.inset = inset
        self.draw_grid_lines = draw_grid_lines

    def draw_object_grid(
        self,
        plotter: PlotterInterface,
    ):
        self.square_width = (self.width / self.grid_size_horizontal) - (self.inset * 2)
        self.square_height = (self.height / self.grid_size_vertical) - (self.inset * 2)

        print(f'Grid Square Width = {self.square_width}"')
        print(f'Grid Square Height = {self.square_height}"')

        if self.draw_grid_lines:
            draw_grid_v3(
                plotter=plotter,
                grid_size_horizontal=self.grid_size_horizontal,
                grid_size_vertical=self.grid_size_vertical,
                origin_x=self.origin_x,
                origin_y=self.origin_y,
                height=self.height,
                width=self.width,
            )

        # build set
        list_of_square_coordinates = {}

        for i in range(self.grid_size_horizontal * self.grid_size_vertical):
            self.current_index = i
            self.square_center_x = (
                self.origin_x
                + (self.square_width / 2)
                + (self.current_column * self.square_width)
                + ((self.current_column + 1) * (self.inset * 2))
                - self.inset
            )
            self.square_center_y = (
                self.origin_y
                + (self.square_height / 2)
                + (self.current_row * self.square_height)
                + ((self.current_row + 1) * (self.inset * 2))
                - self.inset
            )
            self.square_start_x = self.square_center_x - (self.square_width * 0.5)
            self.square_end_x = self.square_center_x + (self.square_width * 0.5)
            self.square_start_y = self.square_center_y - (self.square_height * 0.5)
            self.square_end_y = self.square_center_y + (self.square_height * 0.5)

            list_of_square_coordinates[self.current_index] = [
                self.square_start_x,
                self.square_start_y,
                self.square_end_x,
                self.square_end_y,
            ]

            if (i + 1) % self.grid_size_horizontal == 0:
                # move left and down
                self.current_row += 1
                self.current_column = 0
            else:
                # move right
                self.current_column += 1

        # draw objects and remove from set
        available_grid_indices = list(
            range(0, (self.grid_size_horizontal * self.grid_size_vertical))
        )

        drawn_areas = []

        while len(available_grid_indices) > 0:
            start_index = random.choice(available_grid_indices)
            list_from_square_set_bigger_than_start_index = list(
                filter(lambda i: i >= start_index, available_grid_indices)
            )
            end_index = random.choice(list_from_square_set_bigger_than_start_index)
            area_origin_x = min(
                list_of_square_coordinates[start_index][0],
                list_of_square_coordinates[start_index][2],
                list_of_square_coordinates[end_index][0],
                list_of_square_coordinates[end_index][2],
            )
            area_origin_y = min(
                list_of_square_coordinates[start_index][1],
                list_of_square_coordinates[start_index][3],
                list_of_square_coordinates[end_index][1],
                list_of_square_coordinates[end_index][3],
            )
            area_end_x = max(
                list_of_square_coordinates[start_index][0],
                list_of_square_coordinates[start_index][2],
                list_of_square_coordinates[end_index][0],
                list_of_square_coordinates[end_index][2],
            )
            area_end_y = max(
                list_of_square_coordinates[start_index][1],
                list_of_square_coordinates[start_index][3],
                list_of_square_coordinates[end_index][1],
                list_of_square_coordinates[end_index][3],
            )

            drawing_area_overlaps = False
            for drawn_area in drawn_areas:
                excluded_area_start_x = round(drawn_area[0], 3)
                excluded_area_start_y = round(drawn_area[1], 3)
                excluded_area_end_x = round(drawn_area[2], 3)
                excluded_area_end_y = round(drawn_area[3], 3)
                rounded_area_origin_x = round(area_origin_x, 3)
                rounded_area_origin_y = round(area_origin_y, 3)
                rounded_area_end_x = round(area_end_x, 3)
                rounded_area_end_y = round(area_end_y, 3)
                if (
                    excluded_area_start_x
                    <= rounded_area_origin_x
                    <= excluded_area_end_x
                    or excluded_area_start_x
                    <= rounded_area_end_x
                    <= excluded_area_end_x
                    or rounded_area_origin_x
                    <= excluded_area_start_x
                    <= rounded_area_end_x
                    or rounded_area_origin_x
                    <= excluded_area_end_x
                    <= rounded_area_end_x
                ) and (
                    excluded_area_start_y
                    <= rounded_area_origin_y
                    <= excluded_area_end_y
                    or excluded_area_start_y
                    <= rounded_area_end_y
                    <= excluded_area_end_y
                    or rounded_area_origin_y
                    <= excluded_area_start_y
                    <= rounded_area_end_y
                    or rounded_area_origin_y
                    <= excluded_area_end_y
                    <= rounded_area_end_y
                ):
                    drawing_area_overlaps = True
                    break

            if drawing_area_overlaps:
                continue

            self.object_logic(
                plotter=plotter,
                area_origin_x=area_origin_x,
                area_origin_y=area_origin_y,
                area_end_x=area_end_x,
                area_end_y=area_end_y,
            )

            drawn_areas.append([area_origin_x, area_origin_y, area_end_x, area_end_y])

            # remove from square set
            squares_to_remove = []
            for square_index in available_grid_indices:
                square_coordinates = list_of_square_coordinates[square_index]
                square_start_x = square_coordinates[0]
                square_start_y = square_coordinates[1]
                square_end_x = square_coordinates[2]
                square_end_y = square_coordinates[3]
                if (
                    square_start_x >= area_origin_x
                    and square_start_y >= area_origin_y
                    and square_end_x <= area_end_x
                    and square_end_y <= area_end_y
                ):
                    squares_to_remove.append(square_index)

            available_grid_indices = list(
                filter(
                    lambda item: item not in squares_to_remove, available_grid_indices
                )
            )

    def object_logic(
        self,
        plotter: PlotterInterface,
        area_origin_x: float,
        area_origin_y: float,
        area_end_x: float,
        area_end_y: float,
    ):
        height = max(area_end_y, area_origin_y) - min(area_end_y, area_origin_y)
        width = max(area_end_x, area_origin_x) - min(area_end_x, area_origin_x)

        draw_rectangle_with_origin(
            plotter=plotter,
            height=height,
            width=width,
            origin_x=area_origin_x,
            origin_y=area_origin_y,
        )
        return
