from projects.grid import draw_grid_v3
from utils.plotter_interface import PlotterInterface
from projects.border.border import draw_border_right
from projects.text.text import HorizontalText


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

    def draw_header_row_top_section(
        self, plotter: PlotterInterface, boxes_per_day: int = 1
    ):
        for w in range(self.weeks):
            for d in range(7):
                text = "s"
                if d == 0:
                    text = "m"
                elif d == 1:
                    text = "t"
                elif d == 2:
                    text = "w"
                elif d == 3:
                    text = "t"
                elif d == 4:
                    text = "f"
                elif d == 5:
                    text = "s"
                elif d == 6:
                    text = "s"

                text_width = 0.1
                text_origin_x = (
                    self.origin_x
                    + ((self.week_column_width / 7) * d)
                    + (self.week_column_width / 7) / 2
                    - (text_width / 2)
                    + (self.week_column_width * w)
                    + (self.padding * w)
                )
                text_origin_y = self.origin_y + text_width
                text = HorizontalText(
                    plotter=plotter,
                    text=text,
                    origin_x=text_origin_x,
                    origin_y=text_origin_y,
                    width=text_width,
                    height=text_width,
                )
                text.draw_text()
