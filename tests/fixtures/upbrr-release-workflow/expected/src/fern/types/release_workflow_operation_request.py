

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_id import WorkflowId
from .workflow_operation_id import WorkflowOperationId


class ReleaseWorkflowOperationRequest(UniversalBaseModel):
    operation_id: typing_extensions.Annotated[
        WorkflowOperationId, FieldMetadata(alias="operationId"), pydantic.Field(alias="operationId")
    ]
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
