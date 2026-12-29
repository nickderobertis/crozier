

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cache_metadata import CacheMetadata
from .citation_metadata import CitationMetadata
from .content import Content
from .event_actions_output import EventActionsOutput
from .finish_reason import FinishReason
from .generate_content_response_usage_metadata import GenerateContentResponseUsageMetadata
from .grounding_metadata import GroundingMetadata
from .live_server_go_away import LiveServerGoAway
from .live_server_session_resumption_update import LiveServerSessionResumptionUpdate
from .logprobs_result import LogprobsResult
from .node_info import NodeInfo
from .transcription import Transcription
from .turn_complete_reason import TurnCompleteReason
from .voice_activity import VoiceActivity


class EventOutput(UniversalBaseModel):
    """
    Represents an event in a conversation between agents and users.

    It is used to store the content of the conversation, as well as the actions
    taken by the agents like function calls, etc.
    """

    model_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="modelVersion"), pydantic.Field(alias="modelVersion")
    ] = None
    content: typing.Optional[Content] = None
    grounding_metadata: typing_extensions.Annotated[
        typing.Optional[GroundingMetadata],
        FieldMetadata(alias="groundingMetadata"),
        pydantic.Field(alias="groundingMetadata"),
    ] = None
    partial: typing.Optional[bool] = None
    turn_complete: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="turnComplete"), pydantic.Field(alias="turnComplete")
    ] = None
    turn_complete_reason: typing_extensions.Annotated[
        typing.Optional[TurnCompleteReason],
        FieldMetadata(alias="turnCompleteReason"),
        pydantic.Field(alias="turnCompleteReason"),
    ] = None
    finish_reason: typing_extensions.Annotated[
        typing.Optional[FinishReason], FieldMetadata(alias="finishReason"), pydantic.Field(alias="finishReason")
    ] = None
    error_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="errorCode"), pydantic.Field(alias="errorCode")
    ] = None
    error_message: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="errorMessage"), pydantic.Field(alias="errorMessage")
    ] = None
    interrupted: typing.Optional[bool] = None
    custom_metadata: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="customMetadata"),
        pydantic.Field(alias="customMetadata"),
    ] = None
    usage_metadata: typing_extensions.Annotated[
        typing.Optional[GenerateContentResponseUsageMetadata],
        FieldMetadata(alias="usageMetadata"),
        pydantic.Field(alias="usageMetadata"),
    ] = None
    live_session_resumption_update: typing_extensions.Annotated[
        typing.Optional[LiveServerSessionResumptionUpdate],
        FieldMetadata(alias="liveSessionResumptionUpdate"),
        pydantic.Field(alias="liveSessionResumptionUpdate"),
    ] = None
    live_session_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="liveSessionId"), pydantic.Field(alias="liveSessionId")
    ] = None
    go_away: typing_extensions.Annotated[
        typing.Optional[LiveServerGoAway], FieldMetadata(alias="goAway"), pydantic.Field(alias="goAway")
    ] = None
    voice_activity: typing_extensions.Annotated[
        typing.Optional[VoiceActivity], FieldMetadata(alias="voiceActivity"), pydantic.Field(alias="voiceActivity")
    ] = None
    input_transcription: typing_extensions.Annotated[
        typing.Optional[Transcription],
        FieldMetadata(alias="inputTranscription"),
        pydantic.Field(alias="inputTranscription"),
    ] = None
    output_transcription: typing_extensions.Annotated[
        typing.Optional[Transcription],
        FieldMetadata(alias="outputTranscription"),
        pydantic.Field(alias="outputTranscription"),
    ] = None
    avg_logprobs: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="avgLogprobs"), pydantic.Field(alias="avgLogprobs")
    ] = None
    logprobs_result: typing_extensions.Annotated[
        typing.Optional[LogprobsResult], FieldMetadata(alias="logprobsResult"), pydantic.Field(alias="logprobsResult")
    ] = None
    cache_metadata: typing_extensions.Annotated[
        typing.Optional[CacheMetadata], FieldMetadata(alias="cacheMetadata"), pydantic.Field(alias="cacheMetadata")
    ] = None
    citation_metadata: typing_extensions.Annotated[
        typing.Optional[CitationMetadata],
        FieldMetadata(alias="citationMetadata"),
        pydantic.Field(alias="citationMetadata"),
    ] = None
    interaction_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="interactionId"), pydantic.Field(alias="interactionId")
    ] = None
    environment_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="environmentId"), pydantic.Field(alias="environmentId")
    ] = None
    invocation_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="invocationId"), pydantic.Field(alias="invocationId")
    ] = None
    author: typing.Optional[str] = None
    actions: typing.Optional[EventActionsOutput] = None
    output: typing.Optional[typing.Any] = None
    node_info: typing_extensions.Annotated[
        typing.Optional[NodeInfo], FieldMetadata(alias="nodeInfo"), pydantic.Field(alias="nodeInfo")
    ] = None
    long_running_tool_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="longRunningToolIds"),
        pydantic.Field(alias="longRunningToolIds"),
    ] = None
    branch: typing.Optional[str] = None
    isolation_scope: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="isolationScope"), pydantic.Field(alias="isolationScope")
    ] = None
    id: typing.Optional[str] = None
    timestamp: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
