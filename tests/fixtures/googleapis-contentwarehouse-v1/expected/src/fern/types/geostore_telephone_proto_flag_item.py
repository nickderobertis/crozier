

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTelephoneProtoFlagItem(enum.StrEnum):
    FLAG_NO_COLD_CALLS = "FLAG_NO_COLD_CALLS"
    FLAG_PREFERRED = "FLAG_PREFERRED"

    def visit(
        self, flag_no_cold_calls: typing.Callable[[], T_Result], flag_preferred: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreTelephoneProtoFlagItem.FLAG_NO_COLD_CALLS:
            return flag_no_cold_calls()
        if self is GeostoreTelephoneProtoFlagItem.FLAG_PREFERRED:
            return flag_preferred()
