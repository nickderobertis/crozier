

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_step_dto import WorkflowStepDto
from .workflow_trigger import WorkflowTrigger


class WorkflowResponseDto(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Workflow description
    """

    enabled: bool = pydantic.Field()
    """
    Workflow enabled
    """

    id: str = pydantic.Field()
    """
    Workflow ID
    """

    logging: bool = pydantic.Field()
    """
    Workflow logs run results
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Workflow name
    """

    steps: typing.List[WorkflowStepDto] = pydantic.Field()
    """
    Workflow steps
    """

    trigger: WorkflowTrigger = pydantic.Field()
    """
    Workflow trigger type
    """

    updated_at: typing_extensions.Annotated[
        str, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Update date")
    ]
    """
    Update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
