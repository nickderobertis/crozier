

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem(enum.StrEnum):
    SOCIAL_CONNECTION_UNKNOWN = "SOCIAL_CONNECTION_UNKNOWN"
    NO_CONNECTION = "NO_CONNECTION"
    GPLUS_SECOND_HOP = "GPLUS_SECOND_HOP"
    DIRECT_CONNECTION = "DIRECT_CONNECTION"
    SELF = "SELF"

    def visit(
        self,
        social_connection_unknown: typing.Callable[[], T_Result],
        no_connection: typing.Callable[[], T_Result],
        gplus_second_hop: typing.Callable[[], T_Result],
        direct_connection: typing.Callable[[], T_Result],
        self_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem.SOCIAL_CONNECTION_UNKNOWN:
            return social_connection_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem.NO_CONNECTION:
            return no_connection()
        if self is AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem.GPLUS_SECOND_HOP:
            return gplus_second_hop()
        if self is AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem.DIRECT_CONNECTION:
            return direct_connection()
        if self is AppsPeopleOzExternalMergedpeopleapiSocialConnectionTypeItem.SELF:
            return self_()
