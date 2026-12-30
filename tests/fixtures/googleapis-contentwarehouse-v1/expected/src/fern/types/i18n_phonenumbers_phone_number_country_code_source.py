

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class I18NPhonenumbersPhoneNumberCountryCodeSource(enum.StrEnum):
    """
    The source from which the country_code is derived.
    """

    UNSPECIFIED = "UNSPECIFIED"
    FROM_NUMBER_WITH_PLUS_SIGN = "FROM_NUMBER_WITH_PLUS_SIGN"
    FROM_NUMBER_WITH_IDD = "FROM_NUMBER_WITH_IDD"
    FROM_NUMBER_WITHOUT_PLUS_SIGN = "FROM_NUMBER_WITHOUT_PLUS_SIGN"
    FROM_DEFAULT_COUNTRY = "FROM_DEFAULT_COUNTRY"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        from_number_with_plus_sign: typing.Callable[[], T_Result],
        from_number_with_idd: typing.Callable[[], T_Result],
        from_number_without_plus_sign: typing.Callable[[], T_Result],
        from_default_country: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is I18NPhonenumbersPhoneNumberCountryCodeSource.UNSPECIFIED:
            return unspecified()
        if self is I18NPhonenumbersPhoneNumberCountryCodeSource.FROM_NUMBER_WITH_PLUS_SIGN:
            return from_number_with_plus_sign()
        if self is I18NPhonenumbersPhoneNumberCountryCodeSource.FROM_NUMBER_WITH_IDD:
            return from_number_with_idd()
        if self is I18NPhonenumbersPhoneNumberCountryCodeSource.FROM_NUMBER_WITHOUT_PLUS_SIGN:
            return from_number_without_plus_sign()
        if self is I18NPhonenumbersPhoneNumberCountryCodeSource.FROM_DEFAULT_COUNTRY:
            return from_default_country()
