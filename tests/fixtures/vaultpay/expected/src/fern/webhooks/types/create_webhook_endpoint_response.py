

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_webhook_endpoint_response_status import CreateWebhookEndpointResponseStatus


class CreateWebhookEndpointResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    url: typing.Optional[str] = None
    events: typing.Optional[typing.List[str]] = None
    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    The signing secret. **Only returned once at creation time.**
    """

    status: typing.Optional[CreateWebhookEndpointResponseStatus] = None
    created_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
