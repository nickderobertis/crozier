

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MetadataFieldTypeEnum(enum.StrEnum):
    """
    * `int` - Integer
    * `str` - String
    * `bool` - Boolean
    * `url` - Url
    * `multiline_str` - Multiline String
    """

    INT = "int"
    STR = "str"
    BOOL = "bool"
    URL = "url"
    MULTILINE_STR = "multiline_str"

    def visit(
        self,
        int_: typing.Callable[[], T_Result],
        str: typing.Callable[[], T_Result],
        bool_: typing.Callable[[], T_Result],
        url: typing.Callable[[], T_Result],
        multiline_str: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MetadataFieldTypeEnum.INT:
            return int_()
        if self is MetadataFieldTypeEnum.STR:
            return str()
        if self is MetadataFieldTypeEnum.BOOL:
            return bool_()
        if self is MetadataFieldTypeEnum.URL:
            return url()
        if self is MetadataFieldTypeEnum.MULTILINE_STR:
            return multiline_str()
