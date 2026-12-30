

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKeyKeyType(enum.StrEnum):
    UNKNOWN_KEY_TYPE = "UNKNOWN_KEY_TYPE"
    PHONE = "PHONE"
    OBFUSCATED_GAIA_ID = "OBFUSCATED_GAIA_ID"

    def visit(
        self,
        unknown_key_type: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        obfuscated_gaia_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKeyKeyType.UNKNOWN_KEY_TYPE:
            return unknown_key_type()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKeyKeyType.PHONE:
            return phone()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppReachabilityReachabilityKeyKeyType.OBFUSCATED_GAIA_ID:
            return obfuscated_gaia_id()
