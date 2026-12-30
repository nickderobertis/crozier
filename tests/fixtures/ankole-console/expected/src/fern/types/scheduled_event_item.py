

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .scheduled_event_item_kind import ScheduledEventItemKind
from .scheduled_event_item_status import ScheduledEventItemStatus


class ScheduledEventItem(UniversalBaseModel):
    """
    One concrete fire: a one-shot checkback or one slot of a cron schedule.
    """

    actor_event_id: typing.Optional[str] = None
    agent_uid: str
    automation_job_id: typing.Optional[int] = None
    automation_job_run_id: typing.Optional[int] = None
    binding_name: str
    cancelled_at: typing.Optional[dt.datetime] = None
    cron_fire_slot_at: typing.Optional[dt.datetime] = None
    cron_schedule_id: typing.Optional[str] = None
    due_at: dt.datetime
    fire_attempts: int
    fire_claimed_at: typing.Optional[dt.datetime] = None
    fired_at: typing.Optional[dt.datetime] = None
    id: int
    idempotency_key: str
    inserted_at: dt.datetime
    kind: ScheduledEventItemKind
    last_fire_error: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Stored diagnostic of the last cancellation or failure; `reason` names it. Empty when there is none.
    """

    oban_job_id: typing.Optional[int] = None
    origin_ai_message_id: typing.Optional[str] = None
    provider_thread_id: typing.Optional[str] = None
    requested_at: dt.datetime
    session_id: str
    signal_channel_id: typing.Optional[str] = None
    source_actor_event_id: typing.Optional[str] = None
    source_entry_id: typing.Optional[str] = None
    source_provenance: typing.Dict[str, typing.Any]
    status: ScheduledEventItemStatus
    timezone: str
    tool_call_id: typing.Optional[str] = None
    updated_at: dt.datetime
    wake_payload: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Input of the wake turn. A checkback carries `reason`, `check`, and `context_summary`; a cron fire carries `trigger` and the frozen schedule facts.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
