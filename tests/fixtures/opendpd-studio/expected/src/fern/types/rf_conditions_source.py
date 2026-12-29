

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RfConditionsSource(enum.StrEnum):
    USER_DECLARED = "user_declared"
    INSTRUMENT_IMPORT = "instrument_import"

    def visit(
        self, user_declared: typing.Callable[[], T_Result], instrument_import: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RfConditionsSource.USER_DECLARED:
            return user_declared()
        if self is RfConditionsSource.INSTRUMENT_IMPORT:
            return instrument_import()
