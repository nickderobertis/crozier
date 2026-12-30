

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CategoryOrAll(enum.StrEnum):
    DSP = "dsp"
    STEMS = "stems"
    FINGERPRINT = "fingerprint"
    ALL = "all"

    def visit(
        self,
        dsp: typing.Callable[[], T_Result],
        stems: typing.Callable[[], T_Result],
        fingerprint: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CategoryOrAll.DSP:
            return dsp()
        if self is CategoryOrAll.STEMS:
            return stems()
        if self is CategoryOrAll.FINGERPRINT:
            return fingerprint()
        if self is CategoryOrAll.ALL:
            return all_()
