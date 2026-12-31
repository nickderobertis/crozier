

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .en_ocean_eur_id import EnOceanEurId
from .product_guid import ProductGuid


class EnOceanScanResultItem(UniversalBaseModel):
    """
    EnOcean scan result item
    """

    eur_id: typing_extensions.Annotated[
        typing.Optional[EnOceanEurId], FieldMetadata(alias="eurId"), pydantic.Field(alias="eurId")
    ] = None
    last_seen: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastSeen"),
        pydantic.Field(alias="lastSeen", description="Last time the device was seen"),
    ] = None
    """
    Last time the device was seen
    """

    potential_products: typing_extensions.Annotated[
        typing.Optional[typing.List[ProductGuid]],
        FieldMetadata(alias="potentialProducts"),
        pydantic.Field(
            alias="potentialProducts", description="List of possible products that could have sent the telegram"
        ),
    ] = None
    """
    List of possible products that could have sent the telegram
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
