

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_actions_output_route import EventActionsOutputRoute
from .event_compaction import EventCompaction
from .tool_confirmation import ToolConfirmation
from .ui_widget import UiWidget


class EventActionsOutput(UniversalBaseModel):
    """
    Represents the actions attached to an event.
    """

    skip_summarization: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="skipSummarization"), pydantic.Field(alias="skipSummarization")
    ] = None
    state_delta: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="stateDelta"),
        pydantic.Field(alias="stateDelta"),
    ] = None
    artifact_delta: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, int]],
        FieldMetadata(alias="artifactDelta"),
        pydantic.Field(alias="artifactDelta"),
    ] = None
    transfer_to_agent: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="transferToAgent"), pydantic.Field(alias="transferToAgent")
    ] = None
    escalate: typing.Optional[bool] = None
    requested_auth_configs: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="requestedAuthConfigs"),
        pydantic.Field(alias="requestedAuthConfigs"),
    ] = None
    requested_tool_confirmations: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, ToolConfirmation]],
        FieldMetadata(alias="requestedToolConfirmations"),
        pydantic.Field(alias="requestedToolConfirmations"),
    ] = None
    compaction: typing.Optional[EventCompaction] = None
    end_of_agent: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="endOfAgent"), pydantic.Field(alias="endOfAgent")
    ] = None
    agent_state: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="agentState"),
        pydantic.Field(alias="agentState"),
    ] = None
    rewind_before_invocation_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rewindBeforeInvocationId"),
        pydantic.Field(alias="rewindBeforeInvocationId"),
    ] = None
    route: typing.Optional[EventActionsOutputRoute] = None
    render_ui_widgets: typing_extensions.Annotated[
        typing.Optional[typing.List[UiWidget]],
        FieldMetadata(alias="renderUiWidgets"),
        pydantic.Field(alias="renderUiWidgets"),
    ] = None
    set_model_response: typing_extensions.Annotated[
        typing.Optional[typing.Any], FieldMetadata(alias="setModelResponse"), pydantic.Field(alias="setModelResponse")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
