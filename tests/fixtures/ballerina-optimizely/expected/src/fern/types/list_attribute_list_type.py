

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ListAttributeListType(enum.StrEnum):
    """
    The type of data object which holds targeting ids on your website (cookies, query parameters, zip codes, Global JS variables)
    """

    COOKIES = "cookies"
    QUERY_PARAMETERS = "query_parameters"
    ZIP_CODES = "zip_codes"
    JS_VARIABLES = "js_variables"

    def visit(
        self,
        cookies: typing.Callable[[], T_Result],
        query_parameters: typing.Callable[[], T_Result],
        zip_codes: typing.Callable[[], T_Result],
        js_variables: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListAttributeListType.COOKIES:
            return cookies()
        if self is ListAttributeListType.QUERY_PARAMETERS:
            return query_parameters()
        if self is ListAttributeListType.ZIP_CODES:
            return zip_codes()
        if self is ListAttributeListType.JS_VARIABLES:
            return js_variables()
