

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .webhooks_list_response_data_item_events_item import WebhooksListResponseDataItemEventsItem


class WebhooksListResponseDataItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Partner webhook endpoint id; path parameter `{id}` in update/delete/test/deliveries routes
    """

    url: str = pydantic.Field()
    """
    Destination URL for webhook deliveries
    """

    events: typing.List[WebhooksListResponseDataItemEventsItem] = pydantic.Field()
    """
    Subscribed event types for this endpoint
    """

    is_active: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isActive"),
        pydantic.Field(alias="isActive", description="Whether this endpoint receives deliveries"),
    ]
    """
    Whether this endpoint receives deliveries
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Creation timestamp (ISO 8601)"),
    ]
    """
    Creation timestamp (ISO 8601)
    """

    updated_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="Last update timestamp (ISO 8601)"),
    ]
    """
    Last update timestamp (ISO 8601)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
