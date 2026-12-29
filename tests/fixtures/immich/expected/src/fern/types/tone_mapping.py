

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ToneMapping(enum.StrEnum):
    """
    Tone mapping
    """

    HABLE = "hable"
    MOBIUS = "mobius"
    REINHARD = "reinhard"
    DISABLED = "disabled"

    def visit(
        self,
        hable: typing.Callable[[], T_Result],
        mobius: typing.Callable[[], T_Result],
        reinhard: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ToneMapping.HABLE:
            return hable()
        if self is ToneMapping.MOBIUS:
            return mobius()
        if self is ToneMapping.REINHARD:
            return reinhard()
        if self is ToneMapping.DISABLED:
            return disabled()
