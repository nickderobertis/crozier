

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .task_input_role_cardinality import TaskInputRoleCardinality


class TaskInputRole(UniversalBaseModel):
    id: str
    title: str
    type: str
    formats: typing.List[str]
    extensions: typing.List[str]
    accept: typing.Optional[str] = None
    cardinality: TaskInputRoleCardinality
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
