

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .workflow_share_step_dto import WorkflowShareStepDto
from .workflow_trigger import WorkflowTrigger


class WorkflowShareResponseDto(UniversalBaseModel):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Workflow description
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Workflow name
    """

    steps: typing.List[WorkflowShareStepDto] = pydantic.Field()
    """
    Workflow steps
    """

    trigger: WorkflowTrigger = pydantic.Field()
    """
    Workflow trigger type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
