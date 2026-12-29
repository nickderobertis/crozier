

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeNameDestinationComposite(enum.StrEnum):
    """
    The name of the attribute for the source components.
    """

    UMBRELLA_DESTINATION_IP_ADDRESS = "umbrella.destination.ip_address"
    UMBRELLA_DESTINATION_PORT = "umbrella.destination.port"
    UMBRELLA_DESTINATION_NETWORK_PROTOCOL = "umbrella.destination.network_protocol"

    def visit(
        self,
        umbrella_destination_ip_address: typing.Callable[[], T_Result],
        umbrella_destination_port: typing.Callable[[], T_Result],
        umbrella_destination_network_protocol: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeNameDestinationComposite.UMBRELLA_DESTINATION_IP_ADDRESS:
            return umbrella_destination_ip_address()
        if self is AttributeNameDestinationComposite.UMBRELLA_DESTINATION_PORT:
            return umbrella_destination_port()
        if self is AttributeNameDestinationComposite.UMBRELLA_DESTINATION_NETWORK_PROTOCOL:
            return umbrella_destination_network_protocol()
