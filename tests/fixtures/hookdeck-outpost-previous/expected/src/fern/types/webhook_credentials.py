

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WebhookCredentials(UniversalBaseModel):
    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    The secret used for signing webhook requests. Auto-generated if omitted on creation by admin. Read-only for tenants unless rotating.
    """

    previous_secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    The previous secret used during rotation. Valid for 24 hours by default. Read-only.
    """

    previous_secret_invalid_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO timestamp when the previous secret becomes invalid. Read-only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
