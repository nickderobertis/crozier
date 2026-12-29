

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SubsonicCallRequestF(enum.StrEnum):
    XML = "xml"
    JSON = "json"
    JSONP = "jsonp"

    def visit(
        self,
        xml: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
        jsonp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubsonicCallRequestF.XML:
            return xml()
        if self is SubsonicCallRequestF.JSON:
            return json()
        if self is SubsonicCallRequestF.JSONP:
            return jsonp()
