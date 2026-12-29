

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cron_schedule_item_status import CronScheduleItemStatus
from .schedule_delivery import ScheduleDelivery
from .schedule_payload import SchedulePayload
from .schedule_recurrence import ScheduleRecurrence


class CronScheduleItem(UniversalBaseModel):
    agent_uid: str
    automation_job_id: typing.Optional[int] = None
    binding_name: str
    created_by: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Origin of the schedule; `kind` names the writer.
    """

    delivery: typing.Optional[ScheduleDelivery] = None
    execution_session_id: str = pydantic.Field()
    """
    Derived session `cron:<id>` where every fire runs.
    """

    id: str
    idempotency_key: str
    inserted_at: dt.datetime
    last_fire_at: typing.Optional[dt.datetime] = None
    name: str
    next_fire_at: typing.Optional[dt.datetime] = None
    owner_session_id: str
    payload: SchedulePayload
    schedule: ScheduleRecurrence
    status: CronScheduleItemStatus
    timezone: str
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
