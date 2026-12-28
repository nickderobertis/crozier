

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeContentType(enum.StrEnum):
    STRING = "string"
    TEXT = "text"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    FLOAT = "float"
    DATE = "date"
    TIME = "time"
    DATETIME = "datetime"
    SECRET = "secret"
    FILE = "file"
    CREDENTIAL = "credential"
    CODEBLOCK = "codeblock"
    OBJECT = "object"
    RESOURCE = "resource"

    def visit(
        self,
        string: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        time: typing.Callable[[], T_Result],
        datetime: typing.Callable[[], T_Result],
        secret: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        credential: typing.Callable[[], T_Result],
        codeblock: typing.Callable[[], T_Result],
        object: typing.Callable[[], T_Result],
        resource: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeContentType.STRING:
            return string()
        if self is AttributeContentType.TEXT:
            return text()
        if self is AttributeContentType.INTEGER:
            return integer()
        if self is AttributeContentType.BOOLEAN:
            return boolean()
        if self is AttributeContentType.FLOAT:
            return float_()
        if self is AttributeContentType.DATE:
            return date()
        if self is AttributeContentType.TIME:
            return time()
        if self is AttributeContentType.DATETIME:
            return datetime()
        if self is AttributeContentType.SECRET:
            return secret()
        if self is AttributeContentType.FILE:
            return file()
        if self is AttributeContentType.CREDENTIAL:
            return credential()
        if self is AttributeContentType.CODEBLOCK:
            return codeblock()
        if self is AttributeContentType.OBJECT:
            return object()
        if self is AttributeContentType.RESOURCE:
            return resource()
