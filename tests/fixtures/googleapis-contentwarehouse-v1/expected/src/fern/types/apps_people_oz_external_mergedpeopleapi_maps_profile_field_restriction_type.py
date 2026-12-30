

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestrictionType(enum.StrEnum):
    TYPE_UNSPECIFIED = "TYPE_UNSPECIFIED"
    HIDE_TAGLINE = "HIDE_TAGLINE"

    def visit(
        self, type_unspecified: typing.Callable[[], T_Result], hide_tagline: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestrictionType.TYPE_UNSPECIFIED:
            return type_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiMapsProfileFieldRestrictionType.HIDE_TAGLINE:
            return hide_tagline()
