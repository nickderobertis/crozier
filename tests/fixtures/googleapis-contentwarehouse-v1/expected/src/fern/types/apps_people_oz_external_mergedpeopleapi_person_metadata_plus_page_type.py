

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType(enum.StrEnum):
    """
    DEPRECATED. Please use `Person.plus_page_info` instead.
    """

    PLUS_PAGE_TYPE_UNKNOWN = "PLUS_PAGE_TYPE_UNKNOWN"
    LOCAL = "LOCAL"
    COMPANY = "COMPANY"
    BRAND = "BRAND"
    CELEBRITY = "CELEBRITY"
    CAUSE = "CAUSE"
    ENTERTAINMENT = "ENTERTAINMENT"
    OTHER = "OTHER"
    OBSOLETE_PRIVATE = "OBSOLETE_PRIVATE"

    def visit(
        self,
        plus_page_type_unknown: typing.Callable[[], T_Result],
        local: typing.Callable[[], T_Result],
        company: typing.Callable[[], T_Result],
        brand: typing.Callable[[], T_Result],
        celebrity: typing.Callable[[], T_Result],
        cause: typing.Callable[[], T_Result],
        entertainment: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        obsolete_private: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.PLUS_PAGE_TYPE_UNKNOWN:
            return plus_page_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.LOCAL:
            return local()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.COMPANY:
            return company()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.BRAND:
            return brand()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.CELEBRITY:
            return celebrity()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.CAUSE:
            return cause()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.ENTERTAINMENT:
            return entertainment()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.OTHER:
            return other()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataPlusPageType.OBSOLETE_PRIVATE:
            return obsolete_private()
