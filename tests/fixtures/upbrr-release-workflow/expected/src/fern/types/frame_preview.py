

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_resource_id import PublicResourceId
from .release_snapshot_ref import ReleaseSnapshotRef
from .workflow_id import WorkflowId
from .workflow_revision import WorkflowRevision


class FramePreview(UniversalBaseModel):
    content_url: typing_extensions.Annotated[str, FieldMetadata(alias="contentUrl"), pydantic.Field(alias="contentUrl")]
    disc_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discId"), pydantic.Field(alias="discId")
    ] = None
    disc_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="discName"), pydantic.Field(alias="discName")
    ] = None
    expires_at: typing_extensions.Annotated[str, FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")]
    id: PublicResourceId
    release: ReleaseSnapshotRef
    timestamp_seconds: typing_extensions.Annotated[
        float, FieldMetadata(alias="timestampSeconds"), pydantic.Field(alias="timestampSeconds")
    ]
    workflow_id: typing_extensions.Annotated[
        WorkflowId, FieldMetadata(alias="workflowId"), pydantic.Field(alias="workflowId")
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
