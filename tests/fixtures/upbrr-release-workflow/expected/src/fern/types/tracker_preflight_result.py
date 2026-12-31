

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .required_action import RequiredAction
from .tracker_id import TrackerId
from .tracker_preflight_state import TrackerPreflightState
from .workflow_failure import WorkflowFailure
from .workflow_fingerprint import WorkflowFingerprint


class TrackerPreflightResult(UniversalBaseModel):
    assessed_at: typing_extensions.Annotated[str, FieldMetadata(alias="assessedAt"), pydantic.Field(alias="assessedAt")]
    auth_ready: typing_extensions.Annotated[bool, FieldMetadata(alias="authReady"), pydantic.Field(alias="authReady")]
    banned_groups_ready: typing_extensions.Annotated[
        bool, FieldMetadata(alias="bannedGroupsReady"), pydantic.Field(alias="bannedGroupsReady")
    ]
    claims_ready: typing_extensions.Annotated[
        bool, FieldMetadata(alias="claimsReady"), pydantic.Field(alias="claimsReady")
    ]
    config_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="configFingerprint"), pydantic.Field(alias="configFingerprint")
    ]
    failures: typing.Optional[typing.List[WorkflowFailure]] = None
    fresh_until: typing_extensions.Annotated[str, FieldMetadata(alias="freshUntil"), pydantic.Field(alias="freshUntil")]
    projection_fingerprint: typing_extensions.Annotated[
        WorkflowFingerprint, FieldMetadata(alias="projectionFingerprint"), pydantic.Field(alias="projectionFingerprint")
    ]
    remote_metadata_ready: typing_extensions.Annotated[
        bool, FieldMetadata(alias="remoteMetadataReady"), pydantic.Field(alias="remoteMetadataReady")
    ]
    required_actions: typing_extensions.Annotated[
        typing.Optional[typing.List[RequiredAction]],
        FieldMetadata(alias="requiredActions"),
        pydantic.Field(alias="requiredActions"),
    ] = None
    state: TrackerPreflightState
    tracker_id: typing_extensions.Annotated[
        TrackerId, FieldMetadata(alias="trackerId"), pydantic.Field(alias="trackerId")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
