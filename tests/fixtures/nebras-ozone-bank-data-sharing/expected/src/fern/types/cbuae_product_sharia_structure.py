

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeProductShariaStructure(enum.StrEnum):
    """
    Provides the Islamic finance contract or structure type applied to a product when it has been confirmed as Sharia-compliant.
    """

    IJARA = "Ijara"
    SERVICE_IJARA = "ServiceIjara"
    MURABAHA = "Murabaha"
    MUSHARAKA = "Musharaka"
    TAWARRUQ = "Tawarruq"

    def visit(
        self,
        ijara: typing.Callable[[], T_Result],
        service_ijara: typing.Callable[[], T_Result],
        murabaha: typing.Callable[[], T_Result],
        musharaka: typing.Callable[[], T_Result],
        tawarruq: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeProductShariaStructure.IJARA:
            return ijara()
        if self is CbuaeProductShariaStructure.SERVICE_IJARA:
            return service_ijara()
        if self is CbuaeProductShariaStructure.MURABAHA:
            return murabaha()
        if self is CbuaeProductShariaStructure.MUSHARAKA:
            return musharaka()
        if self is CbuaeProductShariaStructure.TAWARRUQ:
            return tawarruq()
