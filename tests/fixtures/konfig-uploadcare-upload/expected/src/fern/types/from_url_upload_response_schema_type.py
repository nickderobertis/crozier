

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FromUrlUploadResponseSchemaType(enum.StrEnum):
    TOKEN = "token"

    def visit(self, token: typing.Callable[[], T_Result]) -> T_Result:
        if self is FromUrlUploadResponseSchemaType.TOKEN:
            return token()
