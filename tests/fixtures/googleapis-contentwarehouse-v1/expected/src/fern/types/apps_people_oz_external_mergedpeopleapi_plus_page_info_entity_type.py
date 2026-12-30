

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType(enum.StrEnum):
    ENTITY_TYPE_UNSPECIFIED = "ENTITY_TYPE_UNSPECIFIED"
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
        entity_type_unspecified: typing.Callable[[], T_Result],
        local: typing.Callable[[], T_Result],
        company: typing.Callable[[], T_Result],
        brand: typing.Callable[[], T_Result],
        celebrity: typing.Callable[[], T_Result],
        cause: typing.Callable[[], T_Result],
        entertainment: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        obsolete_private: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.ENTITY_TYPE_UNSPECIFIED:
            return entity_type_unspecified()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.LOCAL:
            return local()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.COMPANY:
            return company()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.BRAND:
            return brand()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.CELEBRITY:
            return celebrity()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.CAUSE:
            return cause()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.ENTERTAINMENT:
            return entertainment()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.OTHER:
            return other()
        if self is AppsPeopleOzExternalMergedpeopleapiPlusPageInfoEntityType.OBSOLETE_PRIVATE:
            return obsolete_private()
