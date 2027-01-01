

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .en_ocean_bridge_direction import EnOceanBridgeDirection
from .en_ocean_eur_id import EnOceanEurId
from .service_device import ServiceDevice


class EnOceanServiceDevice(ServiceDevice):
    """
    Enocean service device
    """

    bridge_direction: typing_extensions.Annotated[
        EnOceanBridgeDirection, FieldMetadata(alias="bridgeDirection"), pydantic.Field(alias="bridgeDirection")
    ]
    config: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Configuration of the EnOcean service device.
    """

    eur_id: typing_extensions.Annotated[EnOceanEurId, FieldMetadata(alias="eurId"), pydantic.Field(alias="eurId")]
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSeen"),
        pydantic.Field(alias="lastSeen", description="Last time the device was seen"),
    ] = None
    """
    Last time the device was seen
    """

    signal_strength: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="signalStrength"),
        pydantic.Field(alias="signalStrength", description="Signal strength of the EnOcean device"),
    ] = None
    """
    Signal strength of the EnOcean device
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
