

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetTopologiesByIdExportRequestFormat(enum.StrEnum):
    SVG = "svg"
    PNG = "png"
    HTML = "html"

    def visit(
        self,
        svg: typing.Callable[[], T_Result],
        png: typing.Callable[[], T_Result],
        html: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetTopologiesByIdExportRequestFormat.SVG:
            return svg()
        if self is GetTopologiesByIdExportRequestFormat.PNG:
            return png()
        if self is GetTopologiesByIdExportRequestFormat.HTML:
            return html()
