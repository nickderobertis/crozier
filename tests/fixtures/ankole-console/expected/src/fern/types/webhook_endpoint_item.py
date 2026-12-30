

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .json_value import JsonValue
from .webhook_endpoint_item_mode import WebhookEndpointItemMode
from .webhook_endpoint_item_status import WebhookEndpointItemStatus


class WebhookEndpointItem(UniversalBaseModel):
    agent_uid: str
    automation_job_id: typing.Optional[int] = None
    binding_name: str
    cancelled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    expires_at: dt.datetime
    fired_at: typing.Optional[dt.datetime] = None
    id: str
    label: str
    mode: WebhookEndpointItemMode
    provider_thread_id: typing.Optional[str] = None
    session_id: str
    signal_channel_id: typing.Optional[str] = None
    source_actor_event_id: typing.Optional[str] = None
    source_entry_id: typing.Optional[str] = None
    source_provenance: typing.Optional[JsonValue] = None
    status: WebhookEndpointItemStatus
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
