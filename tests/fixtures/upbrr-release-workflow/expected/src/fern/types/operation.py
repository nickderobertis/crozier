

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operation_kind import OperationKind
from .stage_status import StageStatus
from .workflow_event import WorkflowEvent
from .workflow_failure import WorkflowFailure
from .workflow_id import WorkflowId
from .workflow_operation_id import WorkflowOperationId
from .workflow_operation_item import WorkflowOperationItem
from .workflow_operation_result import WorkflowOperationResult
from .workflow_revision import WorkflowRevision


class Operation(UniversalBaseModel):
    command: str
    completed: int
    completed_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="completedAt"), pydantic.Field(alias="completedAt")
    ] = None
    events: typing.Optional[typing.List[WorkflowEvent]] = None
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    id: WorkflowOperationId
    items: typing.Optional[typing.List[WorkflowOperationItem]] = None
    message: typing.Optional[str] = None
    operation: OperationKind
    phase: typing.Optional[str] = None
    progress: int
    result: typing.Optional[WorkflowOperationResult] = None
    result_revision: typing_extensions.Annotated[
        typing.Optional[WorkflowRevision], FieldMetadata(alias="resultRevision"), pydantic.Field(alias="resultRevision")
    ] = None
    revision: WorkflowRevision
    sequence: int
    started_at: typing_extensions.Annotated[str, FieldMetadata(alias="startedAt"), pydantic.Field(alias="startedAt")]
    status: StageStatus
    total: int
    updated_at: typing_extensions.Annotated[str, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")]
    workflow_id: typing_extensions.Annotated[
        WorkflowId, FieldMetadata(alias="workflowId"), pydantic.Field(alias="workflowId")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
