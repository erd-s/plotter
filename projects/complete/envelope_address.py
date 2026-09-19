from utils.plotter_interface import PlotterInterface
from projects.text.text import HorizontalText


class Envelope:
    plotter: PlotterInterface
    envelope_origin_x: float
    envelope_origin_y: float
    envelope_width: float
    envelope_height: float
    from_name: str
    from_line_one: str
    from_line_two: str
    to_name: str
    to_line_one: str
    to_line_two: str
    text_height: float
    line_space: float

    def __init__(
        self,
        plotter: PlotterInterface,
        envelope_origin_x: float,
        envelope_origin_y: float,
        envelope_width: float,
        envelope_height: float,
        from_name: str,
        from_line_one: str,
        from_line_two: str,
        to_name: str,
        to_line_one: str,
        to_line_two: str,
    ):
        self.plotter = plotter
        self.envelope_origin_x = envelope_origin_x
        self.envelope_origin_y = envelope_origin_y
        self.envelope_width = envelope_width
        self.envelope_height = envelope_height
        self.from_name = from_name
        self.from_line_one = from_line_one
        self.from_line_two = from_line_two
        self.to_name = to_name
        self.to_line_one = to_line_one
        self.to_line_two = to_line_two
        self.text_height = self.envelope_height / 40
        self.line_space = self.text_height * 1.5

    def draw(self):
        from_address_origin_x = self.envelope_origin_x
        from_address_origin_y = self.envelope_origin_y
        from_name_text = HorizontalText(
            plotter=self.plotter,
            text=self.from_name,
            origin_x=from_address_origin_x,
            origin_y=from_address_origin_y,
            height=self.text_height,
        )
        from_name_text.draw_text()
        from_line_one_text = HorizontalText(
            plotter=self.plotter,
            text=self.from_line_one,
            origin_x=from_address_origin_x,
            origin_y=from_address_origin_y + self.line_space,
            height=self.text_height,
        )
        from_line_one_text.draw_text()
        from_line_two_text = HorizontalText(
            plotter=self.plotter,
            text=self.from_line_two,
            origin_x=from_address_origin_x,
            origin_y=from_address_origin_y + (self.line_space * 2),
            height=self.text_height,
        )
        from_line_two_text.draw_text()

        to_address_origin_x = self.envelope_origin_x + (self.envelope_width / 3)
        to_address_origin_y = (
            self.envelope_origin_y + (self.envelope_height / 2) - self.line_space
        )
        to_name_text = HorizontalText(
            plotter=self.plotter,
            text=self.to_name,
            origin_x=to_address_origin_x,
            origin_y=to_address_origin_y,
            height=self.text_height,
        )
        to_name_text.draw_text()
        to_line_one_text = HorizontalText(
            plotter=self.plotter,
            text=self.to_line_one,
            origin_x=to_address_origin_x,
            origin_y=to_address_origin_y + self.line_space,
            height=self.text_height,
        )
        to_line_one_text.draw_text()
        to_line_two_text = HorizontalText(
            plotter=self.plotter,
            text=self.to_line_two,
            origin_x=to_address_origin_x,
            origin_y=to_address_origin_y + (self.line_space * 2),
            height=self.text_height,
        )
        to_line_two_text.draw_text()
