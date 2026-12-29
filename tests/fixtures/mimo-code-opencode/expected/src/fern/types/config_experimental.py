

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .config_experimental_loop_streak_recovery import ConfigExperimentalLoopStreakRecovery
from .config_experimental_max_mode import ConfigExperimentalMaxMode
from .config_experimental_try_best import ConfigExperimentalTryBest
from .config_experimental_uncommitted_hint import ConfigExperimentalUncommittedHint


class ConfigExperimental(UniversalBaseModel):
    disable_paste_summary: typing.Optional[bool] = None
    batch_tool: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable the batch tool
    """

    open_telemetry: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="openTelemetry"),
        pydantic.Field(
            alias="openTelemetry",
            description="Enable OpenTelemetry spans for AI SDK calls (using the 'experimental_telemetry' flag)",
        ),
    ] = None
    """
    Enable OpenTelemetry spans for AI SDK calls (using the 'experimental_telemetry' flag)
    """

    primary_tools: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Tools that should only be available to primary agents.
    """

    continue_loop_on_deny: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Continue the agent loop when a tool call is denied
    """

    try_best: typing.Optional[ConfigExperimentalTryBest] = pydantic.Field(default=None)
    """
    Try-best loop detector thresholds.
    """

    loop_streak_recovery: typing.Optional[ConfigExperimentalLoopStreakRecovery] = pydantic.Field(default=None)
    """
    Loop-streak request-layer recovery (experimental).
    """

    uncommitted_hint: typing.Optional[ConfigExperimentalUncommittedHint] = pydantic.Field(default=None)
    """
    Turn-end uncommitted-changes soft hint (experimental).
    """

    mcp_timeout: typing.Optional[int] = pydantic.Field(default=None)
    """
    Timeout in milliseconds for model context protocol (MCP) requests
    """

    predict_next_prompt: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Predict the user's likely next prompt after each turn and show it as inline ghost text (Tab to accept). Enabled by default; set to false to disable.
    """

    max_mode: typing_extensions.Annotated[
        typing.Optional[ConfigExperimentalMaxMode],
        FieldMetadata(alias="maxMode"),
        pydantic.Field(
            alias="maxMode",
            description="Max mode (experimental): the 'max' agent runs N parallel reasoning candidates each step, picks the best via a judge call, and executes only the winner.",
        ),
    ] = None
    """
    Max mode (experimental): the 'max' agent runs N parallel reasoning candidates each step, picks the best via a judge call, and executes only the winner.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
