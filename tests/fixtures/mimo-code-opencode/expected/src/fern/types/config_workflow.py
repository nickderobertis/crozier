

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConfigWorkflow(UniversalBaseModel):
    """
    Dynamic workflow runtime settings.
    """

    max_concurrent_agents: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxConcurrentAgents"),
        pydantic.Field(
            alias="maxConcurrentAgents",
            description="Process-wide ceiling on subagents running concurrently across ALL workflow runs (including nested children). Default min(16, 2x CPU cores). No upper clamp: the previous 2x-cores hard cap was removed so an operator can match real provider capacity — but that also means a misconfigured value (e.g. an extra zero) can exhaust provider rate limits or host memory. This is the only concurrency ceiling, so set it deliberately.",
        ),
    ] = None
    """
    Process-wide ceiling on subagents running concurrently across ALL workflow runs (including nested children). Default min(16, 2x CPU cores). No upper clamp: the previous 2x-cores hard cap was removed so an operator can match real provider capacity — but that also means a misconfigured value (e.g. an extra zero) can exhaust provider rate limits or host memory. This is the only concurrency ceiling, so set it deliberately.
    """

    max_depth: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxDepth"),
        pydantic.Field(
            alias="maxDepth",
            description="Max nesting depth for workflow()-calls-workflow. Default 8. Exceeding it fails the run.",
        ),
    ] = None
    """
    Max nesting depth for workflow()-calls-workflow. Default 8. Exceeding it fails the run.
    """

    max_lifecycle_agents: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxLifecycleAgents"),
        pydantic.Field(
            alias="maxLifecycleAgents",
            description="Hard ceiling on total agents a single workflow run may spawn over its life. Default 1000. Over-cap agent() calls return null (graceful degradation). PER-RUN, not tree-wide: each child workflow has its own independent budget, so a deep nesting can spawn maxDepth × this over the whole tree (concurrent in-flight is still bounded by maxConcurrentAgents).",
        ),
    ] = None
    """
    Hard ceiling on total agents a single workflow run may spawn over its life. Default 1000. Over-cap agent() calls return null (graceful degradation). PER-RUN, not tree-wide: each child workflow has its own independent budget, so a deep nesting can spawn maxDepth × this over the whole tree (concurrent in-flight is still bounded by maxConcurrentAgents).
    """

    script_deadline_ms: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scriptDeadlineMs"),
        pydantic.Field(
            alias="scriptDeadlineMs",
            description="Wall-clock budget for a whole workflow script, in milliseconds. Default 12h. The sandbox interrupt handler enforces this as a hard kill-switch.",
        ),
    ] = None
    """
    Wall-clock budget for a whole workflow script, in milliseconds. Default 12h. The sandbox interrupt handler enforces this as a hard kill-switch.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
