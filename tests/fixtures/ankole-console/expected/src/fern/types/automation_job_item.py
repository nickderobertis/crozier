

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .automation_job_item_status import AutomationJobItemStatus
from .automation_job_run_item import AutomationJobRunItem
from .json_value import JsonValue


class AutomationJobItem(UniversalBaseModel):
    agent_uid: str
    cancelled_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime
    directory_path: str
    expires_at: typing.Optional[dt.datetime] = None
    id: int
    label: str
    owner_session_id: str
    reply_route: typing.Optional[JsonValue] = None
    runs: typing.List[AutomationJobRunItem]
    source_actor_event_id: typing.Optional[str] = None
    source_entry_id: typing.Optional[str] = None
    source_provenance: typing.Optional[JsonValue] = None
    status: AutomationJobItemStatus
    updated_at: dt.datetime
    wake_on_failure: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
