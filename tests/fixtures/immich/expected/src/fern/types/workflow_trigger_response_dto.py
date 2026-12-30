

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workflow_trigger import WorkflowTrigger
from .workflow_type import WorkflowType


class WorkflowTriggerResponseDto(UniversalBaseModel):
    trigger: WorkflowTrigger = pydantic.Field()
    """
    Trigger type
    """

    types: typing.List[WorkflowType] = pydantic.Field()
    """
    Workflow types
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
