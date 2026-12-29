

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpMeaningComponentSpecificContractsComponentSpecificContractsItem(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    P2LWA = "P2_LWA"

    def visit(self, unspecified: typing.Callable[[], T_Result], p2lwa: typing.Callable[[], T_Result]) -> T_Result:
        if self is NlpMeaningComponentSpecificContractsComponentSpecificContractsItem.UNSPECIFIED:
            return unspecified()
        if self is NlpMeaningComponentSpecificContractsComponentSpecificContractsItem.P2LWA:
            return p2lwa()
