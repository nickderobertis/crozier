

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .azure_service_bus_config import AzureServiceBusConfig
from .azure_service_bus_credentials import AzureServiceBusCredentials
from .filter import Filter
from .topics import Topics


class DestinationCreateAzureServiceBus(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional user-provided ID. An ID will be generated if empty.
    """

    topics: Topics
    filter: typing.Optional[Filter] = None
    config: AzureServiceBusConfig
    credentials: AzureServiceBusCredentials
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Static key-value pairs merged into event metadata on every attempt.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Arbitrary contextual information stored with the destination.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Optional override for the creation timestamp. Intended for importing destinations from another system. Must not be in the future. **Admin (API key) auth only — sending this with JWT auth returns 403.** Defaults to the current time when omitted.
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Optional override for the last-updated timestamp. Intended for importing destinations. Must not be in the future. **Admin (API key) auth only — sending this with JWT auth returns 403.** Defaults to created_at when omitted.
    """

    disabled_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    If set, the destination is created in a disabled state with this timestamp. Must not be in the future. Defaults to null (enabled).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
