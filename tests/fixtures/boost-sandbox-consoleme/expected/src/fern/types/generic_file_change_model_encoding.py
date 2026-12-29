

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GenericFileChangeModelEncoding(enum.StrEnum):
    YAML = "yaml"
    JSON = "json"
    HCL = "hcl"
    TEXT = "text"

    def visit(
        self,
        yaml: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
        hcl: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GenericFileChangeModelEncoding.YAML:
            return yaml()
        if self is GenericFileChangeModelEncoding.JSON:
            return json()
        if self is GenericFileChangeModelEncoding.HCL:
            return hcl()
        if self is GenericFileChangeModelEncoding.TEXT:
            return text()
