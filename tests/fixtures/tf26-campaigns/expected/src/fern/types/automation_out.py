

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .automation_out_email_format import AutomationOutEmailFormat
from .automation_out_kind import AutomationOutKind


class AutomationOut(UniversalBaseModel):
    id: str
    title: str
    prompt: str
    hour: int
    minute: int
    weekdays: typing.List[int]
    web_search: bool
    email_enabled: bool
    email_format: AutomationOutEmailFormat
    kind: AutomationOutKind
    condition: typing.Dict[str, typing.Any]
    interval_minutes: typing.Optional[int] = None
    window_start_minute: typing.Optional[int] = None
    window_end_minute: typing.Optional[int] = None
    enabled: bool
    next_run_at: dt.datetime
    last_run_at: typing.Optional[dt.datetime] = None
    last_error: str
    last_condition_met: typing.Optional[bool] = None
    last_observation: typing.Dict[str, typing.Any]
    last_triggered_at: typing.Optional[dt.datetime] = None
    created_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
