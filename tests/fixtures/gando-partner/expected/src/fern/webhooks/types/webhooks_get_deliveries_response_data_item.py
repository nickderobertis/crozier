

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .webhooks_get_deliveries_response_data_item_event_type import WebhooksGetDeliveriesResponseDataItemEventType


class WebhooksGetDeliveriesResponseDataItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Webhook delivery unique identifier
    """

    event_type: typing_extensions.Annotated[
        WebhooksGetDeliveriesResponseDataItemEventType,
        FieldMetadata(alias="eventType"),
        pydantic.Field(alias="eventType", description="Event type delivered"),
    ]
    """
    Event type delivered
    """

    status_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="statusCode"),
        pydantic.Field(alias="statusCode", description="HTTP status code returned by your endpoint"),
    ] = None
    """
    HTTP status code returned by your endpoint
    """

    error: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message when delivery failed
    """

    attempt_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="attemptCount"),
        pydantic.Field(alias="attemptCount", description="Delivery attempt number (1-based)"),
    ]
    """
    Delivery attempt number (1-based)
    """

    delivered_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deliveredAt"),
        pydantic.Field(alias="deliveredAt", description="ISO 8601 timestamp when delivery succeeded"),
    ] = None
    """
    ISO 8601 timestamp when delivery succeeded
    """

    next_retry_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="nextRetryAt"),
        pydantic.Field(alias="nextRetryAt", description="ISO 8601 timestamp of the next retry, if scheduled"),
    ] = None
    """
    ISO 8601 timestamp of the next retry, if scheduled
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Delivery record creation timestamp (ISO 8601)"),
    ]
    """
    Delivery record creation timestamp (ISO 8601)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
