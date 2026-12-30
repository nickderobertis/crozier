

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiGplusExtendedDataContentRestriction(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    PUBLIC = "PUBLIC"
    DISCOVERY = "DISCOVERY"
    WALLED_GARDEN = "WALLED_GARDEN"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
        discovery: typing.Callable[[], T_Result],
        walled_garden: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiGplusExtendedDataContentRestriction.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiGplusExtendedDataContentRestriction.PUBLIC:
            return public()
        if self is AppsPeopleOzExternalMergedpeopleapiGplusExtendedDataContentRestriction.DISCOVERY:
            return discovery()
        if self is AppsPeopleOzExternalMergedpeopleapiGplusExtendedDataContentRestriction.WALLED_GARDEN:
            return walled_garden()
