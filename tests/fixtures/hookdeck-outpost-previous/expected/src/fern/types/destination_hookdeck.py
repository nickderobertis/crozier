

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .filter import Filter
from .hookdeck_credentials import HookdeckCredentials
from .topics import Topics


class DestinationHookdeck(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Control plane generated ID or user provided ID for the destination.
    """

    topics: Topics
    filter: typing.Optional[Filter] = None
    disabled_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO Date when the destination was disabled, or null if enabled.
    """

    created_at: dt.datetime = pydantic.Field()
    """
    ISO Date when the destination was created.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    ISO Date when the destination was last updated.
    """

    config: typing.Optional[typing.Any] = None
    credentials: HookdeckCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Static key-value pairs merged into event metadata on every attempt.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Arbitrary contextual information stored with the destination.
    """

    target: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable representation of the destination target (Hookdeck). Read-only.
    """

    target_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    A URL link to the destination target (e.g., Hookdeck dashboard). Read-only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
