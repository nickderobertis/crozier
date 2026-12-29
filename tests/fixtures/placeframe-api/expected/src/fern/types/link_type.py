

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LinkType(enum.StrEnum):
    NONE = "none"
    ADDRESS = "address"
    ANNOTATION = "annotation"
    IMAGE_LIST = "image_list"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        address: typing.Callable[[], T_Result],
        annotation: typing.Callable[[], T_Result],
        image_list: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LinkType.NONE:
            return none()
        if self is LinkType.ADDRESS:
            return address()
        if self is LinkType.ANNOTATION:
            return annotation()
        if self is LinkType.IMAGE_LIST:
            return image_list()
