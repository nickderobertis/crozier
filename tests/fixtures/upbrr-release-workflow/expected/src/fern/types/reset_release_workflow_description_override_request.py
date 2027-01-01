

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_set_ref import DescriptionSetRef
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class ResetReleaseWorkflowDescriptionOverrideRequest(UniversalBaseModel):
    descriptions: DescriptionSetRef
    expected_revision: typing_extensions.Annotated[
        WorkflowRevision, FieldMetadata(alias="expectedRevision"), pydantic.Field(alias="expectedRevision")
    ]
    group_key: typing_extensions.Annotated[str, FieldMetadata(alias="groupKey"), pydantic.Field(alias="groupKey")]
    idempotency_key: typing_extensions.Annotated[
        str, FieldMetadata(alias="idempotencyKey"), pydantic.Field(alias="idempotencyKey")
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
