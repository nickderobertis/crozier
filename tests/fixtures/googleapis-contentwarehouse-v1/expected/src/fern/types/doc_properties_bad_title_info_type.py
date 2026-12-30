

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocPropertiesBadTitleInfoType(enum.StrEnum):
    NOT_BAD = "NOT_BAD"
    MISSING_OR_MEANINGLESS = "MISSING_OR_MEANINGLESS"
    BOILERPLATE = "BOILERPLATE"
    FOREIGN = "FOREIGN"
    UNREADABLE = "UNREADABLE"
    NAKED = "NAKED"
    NO_QUERY_SUPPORT = "NO_QUERY_SUPPORT"
    NO_SITE_INFO = "NO_SITE_INFO"

    def visit(
        self,
        not_bad: typing.Callable[[], T_Result],
        missing_or_meaningless: typing.Callable[[], T_Result],
        boilerplate: typing.Callable[[], T_Result],
        foreign: typing.Callable[[], T_Result],
        unreadable: typing.Callable[[], T_Result],
        naked: typing.Callable[[], T_Result],
        no_query_support: typing.Callable[[], T_Result],
        no_site_info: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocPropertiesBadTitleInfoType.NOT_BAD:
            return not_bad()
        if self is DocPropertiesBadTitleInfoType.MISSING_OR_MEANINGLESS:
            return missing_or_meaningless()
        if self is DocPropertiesBadTitleInfoType.BOILERPLATE:
            return boilerplate()
        if self is DocPropertiesBadTitleInfoType.FOREIGN:
            return foreign()
        if self is DocPropertiesBadTitleInfoType.UNREADABLE:
            return unreadable()
        if self is DocPropertiesBadTitleInfoType.NAKED:
            return naked()
        if self is DocPropertiesBadTitleInfoType.NO_QUERY_SUPPORT:
            return no_query_support()
        if self is DocPropertiesBadTitleInfoType.NO_SITE_INFO:
            return no_site_info()
