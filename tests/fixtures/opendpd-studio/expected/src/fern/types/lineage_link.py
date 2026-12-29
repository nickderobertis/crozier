

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lineage_relation import LineageRelation
from .run_status import RunStatus
from .task_type import TaskType


class LineageLink(UniversalBaseModel):
    checkpoint_sha256: typing.Optional[str] = None
    relation: LineageRelation
    run_id: str
    status: typing.Optional[RunStatus] = None
    task: typing.Optional[TaskType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
