

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsDeviceInformationScreenInformationOrientation(enum.StrEnum):
    PORTRAIT = "Portrait"
    LANDSCAPE = "Landscape"

    def visit(self, portrait: typing.Callable[[], T_Result], landscape: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeDebtorIndicatorsDeviceInformationScreenInformationOrientation.PORTRAIT:
            return portrait()
        if self is AeDebtorIndicatorsDeviceInformationScreenInformationOrientation.LANDSCAPE:
            return landscape()
