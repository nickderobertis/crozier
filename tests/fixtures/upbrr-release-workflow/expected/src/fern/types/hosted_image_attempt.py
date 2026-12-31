

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_artifact import MediaArtifact
from .media_artifact_set_ref import MediaArtifactSetRef
from .public_resource_id import PublicResourceId
from .stage_status import StageStatus
from .tracker_id import TrackerId
from .workflow_failure import WorkflowFailure


class HostedImageAttempt(UniversalBaseModel):
    artifact_ids: typing_extensions.Annotated[
        typing.List[PublicResourceId], FieldMetadata(alias="artifactIds"), pydantic.Field(alias="artifactIds")
    ]
    attempted_at: typing_extensions.Annotated[
        str, FieldMetadata(alias="attemptedAt"), pydantic.Field(alias="attemptedAt")
    ]
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    fallback: bool
    host: str
    id: PublicResourceId
    media: MediaArtifactSetRef
    results: typing.Optional[typing.List[MediaArtifact]] = None
    status: StageStatus
    tracker_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerId]], FieldMetadata(alias="trackerIds"), pydantic.Field(alias="trackerIds")
    ] = None
    usage_scope: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="usageScope"), pydantic.Field(alias="usageScope")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
