

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class PreviewReleaseWorkflowFrameRequest(UniversalBaseModel):
    disc_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discId"), pydantic.Field(alias="discId")
    ] = None
    expected_revision: typing_extensions.Annotated[
        WorkflowRevision, FieldMetadata(alias="expectedRevision"), pydantic.Field(alias="expectedRevision")
    ]
    idempotency_key: typing_extensions.Annotated[
        str, FieldMetadata(alias="idempotencyKey"), pydantic.Field(alias="idempotencyKey")
    ]
    timestamp_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="timestampSeconds"), pydantic.Field(alias="timestampSeconds")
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
