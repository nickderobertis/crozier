

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_operation_result_kind import WorkflowOperationResultKind
from .workflow_revision import WorkflowRevision


class WorkflowOperationResult(UniversalBaseModel):
    kind: WorkflowOperationResultKind
    ref_id: typing_extensions.Annotated[str, FieldMetadata(alias="refId"), pydantic.Field(alias="refId")]
    ref_revision: typing_extensions.Annotated[
        WorkflowRevision, FieldMetadata(alias="refRevision"), pydantic.Field(alias="refRevision")
    ]
    workflow_revision: typing_extensions.Annotated[
        WorkflowRevision, FieldMetadata(alias="workflowRevision"), pydantic.Field(alias="workflowRevision")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
