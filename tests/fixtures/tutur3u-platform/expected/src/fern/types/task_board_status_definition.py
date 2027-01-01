

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_board_status_definition_status import TaskBoardStatusDefinitionStatus


class TaskBoardStatusDefinition(UniversalBaseModel):
    status: typing.Optional[TaskBoardStatusDefinitionStatus] = None
    name: typing.Optional[str] = None
    color: typing.Optional[str] = None
    allow_multiple: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
