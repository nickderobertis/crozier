

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType(enum.StrEnum):
    UNKNOWN_USER_TYPE = "UNKNOWN_USER_TYPE"
    INVALID = "INVALID"
    GAIA = "GAIA"
    OFF_NETWORK_PHONE = "OFF_NETWORK_PHONE"
    MALFORMED_PHONE_NUMBER = "MALFORMED_PHONE_NUMBER"
    UNKNOWN_PHONE_NUMBER = "UNKNOWN_PHONE_NUMBER"
    ANONYMOUS_PHONE_NUMBER = "ANONYMOUS_PHONE_NUMBER"

    def visit(
        self,
        unknown_user_type: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
        gaia: typing.Callable[[], T_Result],
        off_network_phone: typing.Callable[[], T_Result],
        malformed_phone_number: typing.Callable[[], T_Result],
        unknown_phone_number: typing.Callable[[], T_Result],
        anonymous_phone_number: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType.UNKNOWN_USER_TYPE:
            return unknown_user_type()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType.INVALID:
            return invalid()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType.GAIA:
            return gaia()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType.OFF_NETWORK_PHONE:
            return off_network_phone()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType.MALFORMED_PHONE_NUMBER:
            return malformed_phone_number()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType.UNKNOWN_PHONE_NUMBER:
            return unknown_phone_number()
        if self is AppsPeopleOzExternalMergedpeopleapiHangoutsExtendedDataUserType.ANONYMOUS_PHONE_NUMBER:
            return anonymous_phone_number()
