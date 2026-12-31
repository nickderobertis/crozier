

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .client_injection_outcome import ClientInjectionOutcome
from .public_resource_id import PublicResourceId
from .stage_status import StageStatus
from .tracker_id import TrackerId
from .upload_plan_field import UploadPlanField
from .upload_plan_file import UploadPlanFile
from .workflow_failure import WorkflowFailure
from .workflow_fingerprint import WorkflowFingerprint


class TrackerDryRunReport(UniversalBaseModel):
    client_injection: typing_extensions.Annotated[
        ClientInjectionOutcome, FieldMetadata(alias="clientInjection"), pydantic.Field(alias="clientInjection")
    ]
    display_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ]
    endpoint: typing.Optional[str] = None
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    fields: typing.Optional[typing.List[UploadPlanField]] = None
    files: typing.Optional[typing.List[UploadPlanFile]] = None
    prepared_operation_id: typing_extensions.Annotated[
        typing.Optional[PublicResourceId],
        FieldMetadata(alias="preparedOperationId"),
        pydantic.Field(alias="preparedOperationId"),
    ] = None
    semantic_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="semanticFingerprint"), pydantic.Field(alias="semanticFingerprint")
    ]
    status: StageStatus
    torrent_artifact_id: typing_extensions.Annotated[
        typing.Optional[PublicResourceId],
        FieldMetadata(alias="torrentArtifactId"),
        pydantic.Field(alias="torrentArtifactId"),
    ] = None
    torrent_fingerprint: typing_extensions.Annotated[
        typing.Optional[WorkflowFingerprint],
        FieldMetadata(alias="torrentFingerprint"),
        pydantic.Field(alias="torrentFingerprint"),
    ] = None
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]
    upload_release_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="uploadReleaseName"), pydantic.Field(alias="uploadReleaseName")
    ]
    warnings: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
