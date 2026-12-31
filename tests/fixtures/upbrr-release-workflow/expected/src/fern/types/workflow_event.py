

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operation_failure_code import OperationFailureCode
from .operation_lifecycle import OperationLifecycle
from .operation_recovery import OperationRecovery
from .stage_status import StageStatus
from .workflow_disposition import WorkflowDisposition
from .workflow_event_scope import WorkflowEventScope
from .workflow_event_severity import WorkflowEventSeverity
from .workflow_id import WorkflowId
from .workflow_operation_id import WorkflowOperationId


class WorkflowEvent(UniversalBaseModel):
    command: typing.Optional[str] = None
    completed: typing.Optional[int] = None
    disposition: WorkflowDisposition
    failure_code: typing_extensions.Annotated[
        typing.Optional[OperationFailureCode], FieldMetadata(alias="failureCode"), pydantic.Field(alias="failureCode")
    ] = None
    lifecycle: OperationLifecycle
    message: typing.Optional[str] = None
    operation_id: typing_extensions.Annotated[
        typing.Optional[WorkflowOperationId], FieldMetadata(alias="operationId"), pydantic.Field(alias="operationId")
    ] = None
    phase: typing.Optional[str] = None
    recovery: typing.Optional[OperationRecovery] = None
    scope: WorkflowEventScope
    scope_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="scopeId"), pydantic.Field(alias="scopeId")
    ] = None
    sequence: int
    severity: WorkflowEventSeverity
    state: StageStatus
    timestamp: str
    total: typing.Optional[int] = None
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
