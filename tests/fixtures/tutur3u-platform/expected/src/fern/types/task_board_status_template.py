

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_board_status_definition import TaskBoardStatusDefinition


class TaskBoardStatusTemplate(UniversalBaseModel):
    id: str
    name: str
    description: typing.Optional[str] = None
    statuses: typing.List[TaskBoardStatusDefinition]
    is_default: typing.Optional[bool] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
