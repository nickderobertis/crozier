

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ipv4config import Ipv4Config
from .ipv6config import Ipv6Config
from .network_adapter_dhcp_status import NetworkAdapterDhcpStatus
from .network_adapter_position import NetworkAdapterPosition
from .network_adapter_rdma_status import NetworkAdapterRdmaStatus
from .network_adapter_status import NetworkAdapterStatus


class NetworkAdapter(UniversalBaseModel):
    """
    Represents the networkAdapter on a device.
    """

    adapter_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="adapterId"),
        pydantic.Field(alias="adapterId", description="Instance ID of network adapter."),
    ] = None
    """
    Instance ID of network adapter.
    """

    adapter_position: typing_extensions.Annotated[
        typing.Optional[NetworkAdapterPosition],
        FieldMetadata(alias="adapterPosition"),
        pydantic.Field(alias="adapterPosition"),
    ] = None
    dhcp_status: typing_extensions.Annotated[
        typing.Optional[NetworkAdapterDhcpStatus],
        FieldMetadata(alias="dhcpStatus"),
        pydantic.Field(alias="dhcpStatus", description="Value indicating whether this adapter has DHCP enabled."),
    ] = None
    """
    Value indicating whether this adapter has DHCP enabled.
    """

    dns_servers: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="dnsServers"),
        pydantic.Field(alias="dnsServers", description="The list of DNS Servers of the device."),
    ] = None
    """
    The list of DNS Servers of the device.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    Logical index of the adapter.
    """

    ipv4configuration: typing_extensions.Annotated[
        typing.Optional[Ipv4Config], FieldMetadata(alias="ipv4Configuration"), pydantic.Field(alias="ipv4Configuration")
    ] = None
    ipv6configuration: typing_extensions.Annotated[
        typing.Optional[Ipv6Config], FieldMetadata(alias="ipv6Configuration"), pydantic.Field(alias="ipv6Configuration")
    ] = None
    ipv6link_local_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ipv6LinkLocalAddress"),
        pydantic.Field(alias="ipv6LinkLocalAddress", description="The IPv6 local address."),
    ] = None
    """
    The IPv6 local address.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hardware label for the adapter.
    """

    link_speed: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="linkSpeed"),
        pydantic.Field(alias="linkSpeed", description="Link speed."),
    ] = None
    """
    Link speed.
    """

    mac_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="macAddress"),
        pydantic.Field(alias="macAddress", description="MAC address."),
    ] = None
    """
    MAC address.
    """

    network_adapter_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="networkAdapterName"),
        pydantic.Field(alias="networkAdapterName", description="Network adapter name."),
    ] = None
    """
    Network adapter name.
    """

    node_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nodeId"),
        pydantic.Field(alias="nodeId", description="Node ID of the network adapter."),
    ] = None
    """
    Node ID of the network adapter.
    """

    rdma_status: typing_extensions.Annotated[
        typing.Optional[NetworkAdapterRdmaStatus],
        FieldMetadata(alias="rdmaStatus"),
        pydantic.Field(alias="rdmaStatus", description="Value indicating whether this adapter is RDMA capable."),
    ] = None
    """
    Value indicating whether this adapter is RDMA capable.
    """

    status: typing.Optional[NetworkAdapterStatus] = pydantic.Field(default=None)
    """
    Value indicating whether this adapter is valid.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
