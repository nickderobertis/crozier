

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stage_status import StageStatus


class WorkflowOperationItem(UniversalBaseModel):
    completed: typing.Optional[int] = None
    id: str
    kind: str
    label: str
    message: typing.Optional[str] = None
    phase: typing.Optional[str] = None
    status: StageStatus
    total: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
