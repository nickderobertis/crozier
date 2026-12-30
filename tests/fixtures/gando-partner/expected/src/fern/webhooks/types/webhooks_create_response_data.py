

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .webhooks_create_response_data_events_item import WebhooksCreateResponseDataEventsItem


class WebhooksCreateResponseData(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Partner webhook endpoint id (use as `{id}` in follow-up routes)
    """

    url: str = pydantic.Field()
    """
    Destination URL for webhook deliveries
    """

    events: typing.List[WebhooksCreateResponseDataEventsItem] = pydantic.Field()
    """
    Subscribed event list
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Creation date and time (ISO 8601)"),
    ]
    """
    Creation date and time (ISO 8601)
    """

    secret: str = pydantic.Field()
    """
    Plain signing secret. Returned only once at creation (store it securely).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
