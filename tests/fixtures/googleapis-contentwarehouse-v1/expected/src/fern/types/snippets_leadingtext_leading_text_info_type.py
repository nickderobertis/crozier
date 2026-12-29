

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SnippetsLeadingtextLeadingTextInfoType(enum.StrEnum):
    """
    Type of leading text which is optimized for this type of document.
    """

    INVALID = "INVALID"
    NORMAL = "NORMAL"
    HOMEPAGE = "HOMEPAGE"
    DICTIONARY = "DICTIONARY"
    WIKI = "WIKI"
    SECTION_BOOST = "SECTION_BOOST"
    IN_LIST = "IN_LIST"
    LOW = "LOW"
    SALIENT_NUGGET = "SALIENT_NUGGET"
    SCHEMA_ORG_DESC = "SCHEMA_ORG_DESC"
    SCHEMA_ORG_ANSWER = "SCHEMA_ORG_ANSWER"
    PDF = "PDF"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        normal: typing.Callable[[], T_Result],
        homepage: typing.Callable[[], T_Result],
        dictionary: typing.Callable[[], T_Result],
        wiki: typing.Callable[[], T_Result],
        section_boost: typing.Callable[[], T_Result],
        in_list: typing.Callable[[], T_Result],
        low: typing.Callable[[], T_Result],
        salient_nugget: typing.Callable[[], T_Result],
        schema_org_desc: typing.Callable[[], T_Result],
        schema_org_answer: typing.Callable[[], T_Result],
        pdf: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SnippetsLeadingtextLeadingTextInfoType.INVALID:
            return invalid()
        if self is SnippetsLeadingtextLeadingTextInfoType.NORMAL:
            return normal()
        if self is SnippetsLeadingtextLeadingTextInfoType.HOMEPAGE:
            return homepage()
        if self is SnippetsLeadingtextLeadingTextInfoType.DICTIONARY:
            return dictionary()
        if self is SnippetsLeadingtextLeadingTextInfoType.WIKI:
            return wiki()
        if self is SnippetsLeadingtextLeadingTextInfoType.SECTION_BOOST:
            return section_boost()
        if self is SnippetsLeadingtextLeadingTextInfoType.IN_LIST:
            return in_list()
        if self is SnippetsLeadingtextLeadingTextInfoType.LOW:
            return low()
        if self is SnippetsLeadingtextLeadingTextInfoType.SALIENT_NUGGET:
            return salient_nugget()
        if self is SnippetsLeadingtextLeadingTextInfoType.SCHEMA_ORG_DESC:
            return schema_org_desc()
        if self is SnippetsLeadingtextLeadingTextInfoType.SCHEMA_ORG_ANSWER:
            return schema_org_answer()
        if self is SnippetsLeadingtextLeadingTextInfoType.PDF:
            return pdf()
