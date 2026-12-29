

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PartnershipUpdateRequestDataType(enum.StrEnum):
    PARTNERSHIP = "partnership"

    def visit(self, partnership: typing.Callable[[], T_Result]) -> T_Result:
        if self is PartnershipUpdateRequestDataType.PARTNERSHIP:
            return partnership()
