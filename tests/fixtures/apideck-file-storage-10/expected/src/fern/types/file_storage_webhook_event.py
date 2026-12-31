

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_storage_event_type import FileStorageEventType
from .file_storage_webhook_event_unified_api import FileStorageWebhookEventUnifiedApi


class FileStorageWebhookEvent(UniversalBaseModel):
    consumer_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique consumer identifier. You can freely choose a consumer ID yourself. Most of the time, this is an ID of your internal data model that represents a user or account in your system (for example account:12345). If the consumer doesn't exist yet, Vault will upsert a consumer based on your ID.
    """

    entity_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The service provider's ID of the entity that triggered this event
    """

    entity_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The type entity that triggered this event
    """

    entity_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url to retrieve entity detail.
    """

    event_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique reference to this request event
    """

    execution_attempt: typing.Optional[float] = pydantic.Field(default=None)
    """
    The current count this request event has been attempted
    """

    occurred_at: typing.Optional[str] = pydantic.Field(default=None)
    """
    ISO Datetime for when the original event occurred
    """

    service_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Service provider identifier
    """

    unified_api: typing.Optional[FileStorageWebhookEventUnifiedApi] = pydantic.Field(default=None)
    """
    Name of Apideck Unified API
    """

    event_type: typing.Optional[FileStorageEventType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
