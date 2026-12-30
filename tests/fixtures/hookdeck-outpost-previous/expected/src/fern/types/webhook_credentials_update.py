

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebhookCredentialsUpdate(UniversalBaseModel):
    """
    Partial Webhook credentials for PATCH updates (RFC 7396 merge-patch).
    """

    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    New secret (only allowed for admin).
    """

    previous_secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    Previous secret for rotation (only allowed for admin).
    """

    previous_secret_invalid_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Invalidation time for previous secret (only allowed for admin).
    """

    rotate_secret: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Set to true to rotate the secret. The current secret becomes the previous_secret, and a new secret is generated. `previous_secret_invalid_at` defaults to 24h if not provided.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
