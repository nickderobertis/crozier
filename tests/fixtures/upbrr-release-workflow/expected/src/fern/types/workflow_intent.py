

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .description_instructions import DescriptionInstructions
from .dupe_decision import DupeDecision
from .interaction_mode import InteractionMode
from .media_capture_instructions import MediaCaptureInstructions
from .prepare_input import PrepareInput
from .release_correction_patch import ReleaseCorrectionPatch
from .release_fact_instructions import ReleaseFactInstructions
from .tracker_id import TrackerId
from .tracker_projection_instructions import TrackerProjectionInstructions
from .workflow_execution_mode import WorkflowExecutionMode
from .workflow_media_selection import WorkflowMediaSelection


class WorkflowIntent(UniversalBaseModel):
    correction_patch: typing_extensions.Annotated[
        typing.Optional[ReleaseCorrectionPatch],
        FieldMetadata(alias="correctionPatch"),
        pydantic.Field(alias="correctionPatch"),
    ] = None
    descriptions: typing.Optional[DescriptionInstructions] = None
    duplicate_check_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="duplicateCheckCount"), pydantic.Field(alias="duplicateCheckCount")
    ] = None
    duplicate_decisions: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, DupeDecision]],
        FieldMetadata(alias="duplicateDecisions"),
        pydantic.Field(alias="duplicateDecisions"),
    ] = None
    execution_mode: typing_extensions.Annotated[
        typing.Optional[WorkflowExecutionMode],
        FieldMetadata(alias="executionMode"),
        pydantic.Field(alias="executionMode"),
    ] = None
    fact_instructions: typing_extensions.Annotated[
        typing.Optional[ReleaseFactInstructions],
        FieldMetadata(alias="factInstructions"),
        pydantic.Field(alias="factInstructions"),
    ] = None
    interaction: typing.Optional[InteractionMode] = None
    media: typing.Optional[MediaCaptureInstructions] = None
    media_selection: typing_extensions.Annotated[
        typing.Optional[WorkflowMediaSelection],
        FieldMetadata(alias="mediaSelection"),
        pydantic.Field(alias="mediaSelection"),
    ] = None
    no_seed: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="noSeed"), pydantic.Field(alias="noSeed")
    ] = None
    preparation: typing.Optional[PrepareInput] = None
    projection_instructions: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, TrackerProjectionInstructions]],
        FieldMetadata(alias="projectionInstructions"),
        pydantic.Field(alias="projectionInstructions"),
    ] = None
    skip_remote_duplicates: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="skipRemoteDuplicates"), pydantic.Field(alias="skipRemoteDuplicates")
    ] = None
    tracker_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerId]], FieldMetadata(alias="trackerIds"), pydantic.Field(alias="trackerIds")
    ] = None
    tracker_input_answers: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Dict[str, typing.Optional[str]]]],
        FieldMetadata(alias="trackerInputAnswers"),
        pydantic.Field(alias="trackerInputAnswers"),
    ] = None
    upload_tracker_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[TrackerId]],
        FieldMetadata(alias="uploadTrackerIds"),
        pydantic.Field(alias="uploadTrackerIds"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
