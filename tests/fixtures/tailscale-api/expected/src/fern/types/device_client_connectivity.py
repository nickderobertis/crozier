

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .device_client_connectivity_client_supports import DeviceClientConnectivityClientSupports
from .device_client_connectivity_latency_value import DeviceClientConnectivityLatencyValue


class DeviceClientConnectivity(UniversalBaseModel):
    """
    clientConnectivity provides a report on the device's current physical network conditions.
    """

    endpoints: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Client's magicsock UDP IP:port endpoints (IPv4 or IPv6).
    """

    mapping_varies_by_dest_ip: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="mappingVariesByDestIP"),
        pydantic.Field(
            alias="mappingVariesByDestIP",
            description="'true' if the host's NAT mappings vary based on the destination IP.",
        ),
    ] = None
    """
    'true' if the host's NAT mappings vary based on the destination IP.
    """

    latency: typing.Optional[typing.Dict[str, DeviceClientConnectivityLatencyValue]] = pydantic.Field(default=None)
    """
    Map of DERP server locations and their current latency.
    """

    client_supports: typing_extensions.Annotated[
        typing.Optional[DeviceClientConnectivityClientSupports],
        FieldMetadata(alias="clientSupports"),
        pydantic.Field(alias="clientSupports", description="Identifies features supported by the client."),
    ] = None
    """
    Identifies features supported by the client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
