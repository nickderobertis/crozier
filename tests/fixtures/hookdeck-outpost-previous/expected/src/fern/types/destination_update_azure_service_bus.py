

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .azure_service_bus_config_update import AzureServiceBusConfigUpdate
from .azure_service_bus_credentials_update import AzureServiceBusCredentialsUpdate
from .filter import Filter
from .topics import Topics


class DestinationUpdateAzureServiceBus(UniversalBaseModel):
    topics: typing.Optional[Topics] = None
    filter: typing.Optional[Filter] = None
    config: typing.Optional[AzureServiceBusConfigUpdate] = None
    credentials: typing.Optional[AzureServiceBusCredentialsUpdate] = None
    delivery_metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Static key-value pairs merged into event metadata on every attempt. Uses JSON merge-patch semantics (RFC 7396): send keys to add/update, null values to delete keys, null for entire field to clear all. Omit or send {} for no change.
    """

    metadata: typing.Optional[typing.Dict[str, typing.Optional[str]]] = pydantic.Field(default=None)
    """
    Arbitrary contextual information stored with the destination. Uses JSON merge-patch semantics (RFC 7396): send keys to add/update, null values to delete keys, null for entire field to clear all. Omit or send {} for no change.
    """

    disabled_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update the disabled state of the destination. Send a timestamp (must not be in the future) to disable, null to enable, or omit to leave unchanged.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
