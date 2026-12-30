

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_error import CallError
from .call_with_includes_result import CallWithIncludesResult
from .call_with_includes_status import CallWithIncludesStatus
from .evaluation_result import EvaluationResult
from .interruption import Interruption
from .latency_block import LatencyBlock
from .message import Message


class CallWithIncludes(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the call
    """

    created_at: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="Timestamp when the call was created"),
    ]
    """
    Timestamp when the call was created
    """

    deleted: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the call has been deleted
    """

    vapi_call_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="vapiCallId"),
        pydantic.Field(alias="vapiCallId", description="VAPI call identifier"),
    ] = None
    """
    VAPI call identifier
    """

    of_one_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ofOneDeviceId"),
        pydantic.Field(alias="ofOneDeviceId", description="Device identifier"),
    ] = None
    """
    Device identifier
    """

    status: CallWithIncludesStatus = pydantic.Field()
    """
    Current status of the call
    """

    result: typing.Optional[CallWithIncludesResult] = pydantic.Field(default=None)
    """
    Result of the call
    """

    failure_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="failureReason"),
        pydantic.Field(alias="failureReason", description="Reason for failure if the call failed"),
    ] = None
    """
    Reason for failure if the call failed
    """

    stereo_recording_url: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="stereoRecordingUrl"),
        pydantic.Field(alias="stereoRecordingUrl", description="URL of the stereo recording"),
    ]
    """
    URL of the stereo recording
    """

    mono_recording_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="monoRecordingUrl"),
        pydantic.Field(alias="monoRecordingUrl", description="URL of the mono recording"),
    ] = None
    """
    URL of the mono recording
    """

    started_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startedAt"),
        pydantic.Field(alias="startedAt", description="When the call started"),
    ] = None
    """
    When the call started
    """

    ended_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endedAt"),
        pydantic.Field(alias="endedAt", description="When the call ended"),
    ] = None
    """
    When the call ended
    """

    region_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="regionId"),
        pydantic.Field(alias="regionId", description="Region identifier"),
    ] = None
    """
    Region identifier
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional metadata for the call
    """

    time_to_first_word: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="timeToFirstWord"),
        pydantic.Field(alias="timeToFirstWord", description="Time to first word in seconds"),
    ] = None
    """
    Time to first word in seconds
    """

    latency_p50: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="latencyP50"),
        pydantic.Field(alias="latencyP50", description="50th percentile latency"),
    ] = None
    """
    50th percentile latency
    """

    latency_p90: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="latencyP90"),
        pydantic.Field(alias="latencyP90", description="90th percentile latency"),
    ] = None
    """
    90th percentile latency
    """

    latency_p95: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="latencyP95"),
        pydantic.Field(alias="latencyP95", description="95th percentile latency"),
    ] = None
    """
    95th percentile latency
    """

    interruption_p50: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="interruptionP50"),
        pydantic.Field(alias="interruptionP50", description="50th percentile interruption"),
    ] = None
    """
    50th percentile interruption
    """

    interruption_p90: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="interruptionP90"),
        pydantic.Field(alias="interruptionP90", description="90th percentile interruption"),
    ] = None
    """
    90th percentile interruption
    """

    interruption_p95: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="interruptionP95"),
        pydantic.Field(alias="interruptionP95", description="95th percentile interruption"),
    ] = None
    """
    95th percentile interruption
    """

    num_interruptions: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numInterruptions"),
        pydantic.Field(alias="numInterruptions", description="Number of interruptions"),
    ] = None
    """
    Number of interruptions
    """

    duration: typing.Optional[float] = pydantic.Field(default=None)
    """
    Duration of the call in seconds
    """

    notes: typing.Optional[str] = pydantic.Field(default=None)
    """
    Notes about the call
    """

    is_read: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isRead"),
        pydantic.Field(alias="isRead", description="Whether the call has been read"),
    ] = None
    """
    Whether the call has been read
    """

    read_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="readBy"),
        pydantic.Field(alias="readBy", description="User ID of who read the call"),
    ] = None
    """
    User ID of who read the call
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(alias="agentId", description="ID of the associated agent"),
    ] = None
    """
    ID of the associated agent
    """

    test_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="testId"),
        pydantic.Field(alias="testId", description="ID of the associated test"),
    ] = None
    """
    ID of the associated test
    """

    test_agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="testAgentId"),
        pydantic.Field(alias="testAgentId", description="ID of the associated test agent"),
    ] = None
    """
    ID of the associated test agent
    """

    scenario_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scenarioId"),
        pydantic.Field(alias="scenarioId", description="ID of the associated scenario"),
    ] = None
    """
    ID of the associated scenario
    """

    messages: typing.Optional[typing.List[Message]] = pydantic.Field(default=None)
    """
    Messages associated with the call
    """

    latency_blocks: typing_extensions.Annotated[
        typing.Optional[typing.List[LatencyBlock]],
        FieldMetadata(alias="latencyBlocks"),
        pydantic.Field(alias="latencyBlocks", description="Latency blocks associated with the call"),
    ] = None
    """
    Latency blocks associated with the call
    """

    interruptions: typing.Optional[typing.List[Interruption]] = pydantic.Field(default=None)
    """
    Interruptions during the call
    """

    evaluation_results: typing_extensions.Annotated[
        typing.Optional[typing.List[EvaluationResult]],
        FieldMetadata(alias="evaluationResults"),
        pydantic.Field(alias="evaluationResults", description="Evaluation results for the call"),
    ] = None
    """
    Evaluation results for the call
    """

    errors: typing.Optional[typing.List[CallError]] = pydantic.Field(default=None)
    """
    Errors associated with the call
    """

    eval_set_to_success: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="evalSetToSuccess"),
        pydantic.Field(alias="evalSetToSuccess", description="Evaluation set success mapping"),
    ] = None
    """
    Evaluation set success mapping
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
