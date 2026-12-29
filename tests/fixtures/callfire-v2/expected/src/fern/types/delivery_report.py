

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .delivery_report_delivery_category import DeliveryReportDeliveryCategory
from .delivery_report_delivery_state import DeliveryReportDeliveryState


class DeliveryReport(UniversalBaseModel):
    """
    ~
    """

    campaign_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="campaignId"), pydantic.Field(alias="campaignId", description="~")
    ] = None
    """
    ~
    """

    carrier: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    delivery_category: typing_extensions.Annotated[
        typing.Optional[DeliveryReportDeliveryCategory],
        FieldMetadata(alias="deliveryCategory"),
        pydantic.Field(alias="deliveryCategory", description="~"),
    ] = None
    """
    ~
    """

    delivery_state: typing_extensions.Annotated[
        typing.Optional[DeliveryReportDeliveryState],
        FieldMetadata(alias="deliveryState"),
        pydantic.Field(alias="deliveryState", description="~"),
    ] = None
    """
    ~
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fromNumber"), pydantic.Field(alias="fromNumber", description="~")
    ] = None
    """
    ~
    """

    message_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="messageText"), pydantic.Field(alias="messageText", description="~")
    ] = None
    """
    ~
    """

    to_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="toNumber"), pydantic.Field(alias="toNumber", description="~")
    ] = None
    """
    ~
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
