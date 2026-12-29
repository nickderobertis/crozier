

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeNameSourceComposite(enum.StrEnum):
    """
    The name of the attributes for the composite source components.
    """

    UMBRELLA_SOURCE_IP_ADDRESS = "umbrella.source.ip_address"

    def visit(self, umbrella_source_ip_address: typing.Callable[[], T_Result]) -> T_Result:
        if self is AttributeNameSourceComposite.UMBRELLA_SOURCE_IP_ADDRESS:
            return umbrella_source_ip_address()
