

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MasterProfileLanguageItemFluency(enum.StrEnum):
    ELEMENTARY = "elementary"
    LIMITED = "limited"
    PROFESSIONAL = "professional"
    FLUENT = "fluent"
    NATIVE = "native"

    def visit(
        self,
        elementary: typing.Callable[[], T_Result],
        limited: typing.Callable[[], T_Result],
        professional: typing.Callable[[], T_Result],
        fluent: typing.Callable[[], T_Result],
        native: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MasterProfileLanguageItemFluency.ELEMENTARY:
            return elementary()
        if self is MasterProfileLanguageItemFluency.LIMITED:
            return limited()
        if self is MasterProfileLanguageItemFluency.PROFESSIONAL:
            return professional()
        if self is MasterProfileLanguageItemFluency.FLUENT:
            return fluent()
        if self is MasterProfileLanguageItemFluency.NATIVE:
            return native()
