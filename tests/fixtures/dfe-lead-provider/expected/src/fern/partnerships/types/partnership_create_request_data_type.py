

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PartnershipCreateRequestDataType(enum.StrEnum):
    PARTNERSHIP = "partnership"

    def visit(self, partnership: typing.Callable[[], T_Result]) -> T_Result:
        if self is PartnershipCreateRequestDataType.PARTNERSHIP:
            return partnership()
