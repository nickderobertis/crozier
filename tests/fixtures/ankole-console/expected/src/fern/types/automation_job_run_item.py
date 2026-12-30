

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .automation_job_run_item_status import AutomationJobRunItemStatus


class AutomationJobRunItem(UniversalBaseModel):
    attempts: int
    error: typing.Optional[str] = None
    exit_code: typing.Optional[int] = None
    finished_at: typing.Optional[dt.datetime] = None
    id: int
    started_at: typing.Optional[dt.datetime] = None
    status: AutomationJobRunItemStatus
    stderr: str
    stdout: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
