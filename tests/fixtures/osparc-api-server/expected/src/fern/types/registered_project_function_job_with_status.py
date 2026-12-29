

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .function_job_status import FunctionJobStatus


class RegisteredProjectFunctionJobWithStatus(UniversalBaseModel):
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    function_uid: str
    inputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    outputs: typing.Optional[typing.Dict[str, typing.Any]] = None
    uid: str
    created_at: dt.datetime
    status: FunctionJobStatus
    project_job_id: typing.Optional[str] = None
    job_creation_task_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
