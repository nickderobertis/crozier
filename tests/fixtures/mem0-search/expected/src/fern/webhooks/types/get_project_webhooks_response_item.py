

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetProjectWebhooksResponseItem(UniversalBaseModel):
    webhook_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier of the webhook
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the webhook
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL endpoint for the webhook
    """

    event_types: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of event types the webhook subscribes to
    """

    is_active: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the webhook is active
    """

    project: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the project the webhook is associated with
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when the webhook was created
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when the webhook was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
