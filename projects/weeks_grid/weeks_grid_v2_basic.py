from projects.grid import draw_grid_v3
from utils.plotter_interface import PlotterInterface
from projects.border.border import draw_border_right
from projects.rectangles.rectangle import draw_rectangle
from projects.text.text import SidewaysText


class WeeksGridV2Basic:
    weeks: int
    origin_x: float
    origin_y: float
    height: float
    width: float
    padding: float
    week_column_width: float
    week_origin_x: float
    shadow_depth: float
    shadow_angle: int = 30
    space_between_sections: float = 0.3
    day_text_height: float = 0.1

    def __init__(
        self,
        weeks: int,
        origin_x: float,
        origin_y: float,
        height: float,
        width: float,
        padding: float = 0.03,
        with_shadow: bool = False,
    ):
        self.weeks = weeks
        self.origin_x = origin_x
        self.origin_y = origin_y
        self.height = height - self.space_between_sections
        self.width = width
        self.padding = padding

        self.week_column_width = (width - (padding * weeks)) / weeks
        self.week_origin_x = origin_x + padding
        self.shadow_depth = self.padding / 10 if with_shadow else 0

    def draw(
        self,
        plotter: PlotterInterface,
    ):
        for w in range(self.weeks):
            for d in range(7):
                text = "s"
                if d == 0:
                    text = "s"
                elif d == 1:
                    text = "s"
                elif d == 2:
                    text = "f"
                elif d == 3:
                    text = "t"
                elif d == 4:
                    text = "w"
                elif d == 5:
                    text = "t"
                elif d == 6:
                    text = "m"

                text_origin_x = (
                    self.origin_x
                    + ((self.week_column_width / 7) * d)
                    + (self.week_column_width / 7) / 2
                    + (self.day_text_height / 2)
                    + (self.week_column_width * w)
                    + (self.padding * w)
                )
                text_origin_y = self.origin_y + self.day_text_height
                text = SidewaysText(
                    plotter=plotter,
                    text=text,
                    origin_x=text_origin_x + self.day_text_height,
                    origin_y=text_origin_y,
                    width=self.day_text_height,
                    height=self.day_text_height,
                )
                text.draw_text()

                letter_border_center_x = text_origin_x + (self.day_text_height / 2)
                letter_border_center_y = text_origin_y + (self.day_text_height / 2)
                letter_border_height = self.day_text_height * 3
                draw_rectangle(
                    plotter=plotter,
                    height=letter_border_height,
                    width=letter_border_height,
                    center_x=letter_border_center_x,
                    center_y=letter_border_center_y,
                )

                height = self.height - self.day_text_height - self.padding
                width = (self.week_column_width / 7) - (self.padding / 4)

                rectangle_origin_y = (
                    text_origin_y + (self.padding + self.day_text_height) * 1.5
                )
                center_y = rectangle_origin_y + (height / 2)
                line_start_y = letter_border_center_y + (letter_border_height / 2)
                line_path = [
                    [letter_border_center_x, line_start_y],
                    [letter_border_center_x, rectangle_origin_y],
                ]
                plotter.draw_path(line_path)

                draw_rectangle(
                    plotter=plotter,
                    height=(height / 2) - (self.padding / 4),
                    width=width,
                    center_x=text_origin_x + (self.day_text_height / 2),
                    center_y=center_y - (height / 4),
                )
                draw_rectangle(
                    plotter=plotter,
                    height=(height / 2) - (self.padding / 4),
                    width=width,
                    center_x=text_origin_x + (self.day_text_height / 2),
                    center_y=center_y + (height / 4),
                )
