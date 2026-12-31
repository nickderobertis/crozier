

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebhookConfigUpdate(UniversalBaseModel):
    """
    Partial Webhook config for PATCH updates (RFC 7396 merge-patch).
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to send the webhook events to.
    """

    custom_headers: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON string of custom HTTP headers to include with every webhook request.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
