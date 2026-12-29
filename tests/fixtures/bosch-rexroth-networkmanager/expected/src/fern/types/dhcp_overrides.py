

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DhcpOverrides(UniversalBaseModel):
    use_dns: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useDns"),
        pydantic.Field(alias="useDns", description="Receive dns servers from dhcp server"),
    ] = None
    """
    Receive dns servers from dhcp server
    """

    use_ntp: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useNtp"),
        pydantic.Field(alias="useNtp", description="Receive ntp servers from dhcp server"),
    ] = None
    """
    Receive ntp servers from dhcp server
    """

    use_mtu: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useMtu"),
        pydantic.Field(
            alias="useMtu",
            description="MTU received from the DHCP server will be set as the MTU of the network interface. If user defined mtu should be used, this value has to be false",
        ),
    ] = None
    """
    MTU received from the DHCP server will be set as the MTU of the network interface. If user defined mtu should be used, this value has to be false
    """

    route_metric: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="routeMetric"),
        pydantic.Field(
            alias="routeMetric",
            description="Use this value for default metric for automatically-added routes. Use this to prioritize routes for devices by setting a lower metric on a preferred interface",
        ),
    ] = None
    """
    Use this value for default metric for automatically-added routes. Use this to prioritize routes for devices by setting a lower metric on a preferred interface
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
