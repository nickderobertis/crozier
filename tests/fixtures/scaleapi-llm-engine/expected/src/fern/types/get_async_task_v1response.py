

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_schema import ResponseSchema
from .task_status import TaskStatus


class GetAsyncTaskV1Response(UniversalBaseModel):
    task_id: str
    status: TaskStatus
    result: typing.Optional[ResponseSchema] = None
    traceback: typing.Optional[str] = None
    status_code: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
