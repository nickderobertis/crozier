

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetMicroserviceStraceRequestFormat(enum.StrEnum):
    FILE = "file"
    STRING = "string"

    def visit(self, file: typing.Callable[[], T_Result], string: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetMicroserviceStraceRequestFormat.FILE:
            return file()
        if self is GetMicroserviceStraceRequestFormat.STRING:
            return string()
