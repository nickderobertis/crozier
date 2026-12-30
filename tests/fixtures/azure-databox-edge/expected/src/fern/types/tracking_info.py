

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackingInfo(UniversalBaseModel):
    """
    Tracking courier information.
    """

    carrier_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="carrierName"),
        pydantic.Field(alias="carrierName", description="Name of the carrier used in the delivery."),
    ] = None
    """
    Name of the carrier used in the delivery.
    """

    serial_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serialNumber"),
        pydantic.Field(alias="serialNumber", description="Serial number of the device being tracked."),
    ] = None
    """
    Serial number of the device being tracked.
    """

    tracking_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="trackingId"),
        pydantic.Field(alias="trackingId", description="Tracking ID of the shipment."),
    ] = None
    """
    Tracking ID of the shipment.
    """

    tracking_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="trackingUrl"),
        pydantic.Field(alias="trackingUrl", description="Tracking URL of the shipment."),
    ] = None
    """
    Tracking URL of the shipment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
