

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DataArrayReadApiGetArrayRequestFormat(enum.StrEnum):
    JSON = "json"
    BASE64 = "base64"

    def visit(self, json: typing.Callable[[], T_Result], base64: typing.Callable[[], T_Result]) -> T_Result:
        if self is DataArrayReadApiGetArrayRequestFormat.JSON:
            return json()
        if self is DataArrayReadApiGetArrayRequestFormat.BASE64:
            return base64()
