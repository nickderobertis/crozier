

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetSerwistPathRequestPath(enum.StrEnum):
    SW_JS = "sw.js"
    SW_JS_MAP = "sw.js.map"

    def visit(self, sw_js: typing.Callable[[], T_Result], sw_js_map: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetSerwistPathRequestPath.SW_JS:
            return sw_js()
        if self is GetSerwistPathRequestPath.SW_JS_MAP:
            return sw_js_map()
