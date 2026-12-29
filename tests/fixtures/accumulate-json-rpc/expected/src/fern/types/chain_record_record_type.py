

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChainRecordRecordType(enum.StrEnum):
    CHAIN = "chain"

    def visit(self, chain: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChainRecordRecordType.CHAIN:
            return chain()
