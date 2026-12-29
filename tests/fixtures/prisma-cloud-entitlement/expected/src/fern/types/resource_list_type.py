

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceListType(enum.StrEnum):
    """
    Resource List Type
    """

    TAG = "TAG"
    RESOURCE_ID = "RESOURCE_ID"
    STRING = "STRING"
    IP_ADDRESS = "IP_ADDRESS"
    NUMBER = "NUMBER"
    RESOURCE_GROUP = "RESOURCE_GROUP"
    COMPUTE_ACCESS_GROUP = "COMPUTE_ACCESS_GROUP"

    def visit(
        self,
        tag: typing.Callable[[], T_Result],
        resource_id: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        ip_address: typing.Callable[[], T_Result],
        number: typing.Callable[[], T_Result],
        resource_group: typing.Callable[[], T_Result],
        compute_access_group: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResourceListType.TAG:
            return tag()
        if self is ResourceListType.RESOURCE_ID:
            return resource_id()
        if self is ResourceListType.STRING:
            return string()
        if self is ResourceListType.IP_ADDRESS:
            return ip_address()
        if self is ResourceListType.NUMBER:
            return number()
        if self is ResourceListType.RESOURCE_GROUP:
            return resource_group()
        if self is ResourceListType.COMPUTE_ACCESS_GROUP:
            return compute_access_group()
