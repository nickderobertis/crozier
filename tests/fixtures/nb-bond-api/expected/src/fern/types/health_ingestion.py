

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .recent_ingestion_error import RecentIngestionError


class HealthIngestion(UniversalBaseModel):
    """
    Runtime state of the in-process ingestion loop
    """

    loop_running: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="loopRunning"),
        pydantic.Field(alias="loopRunning", description="True once startIngestionLoop() has wired its setInterval"),
    ]
    """
    True once startIngestionLoop() has wired its setInterval
    """

    last_block_processed: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lastBlockProcessed"),
        pydantic.Field(
            alias="lastBlockProcessed",
            description="Last block the loop wrote to the projection, or null before the first tick",
        ),
    ] = None
    """
    Last block the loop wrote to the projection, or null before the first tick
    """

    lag: typing.Optional[float] = pydantic.Field(default=None)
    """
    chain.head - ingestion.lastBlockProcessed; null when either side is unknown
    """

    poll_interval_ms: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="pollIntervalMs"),
        pydantic.Field(alias="pollIntervalMs", description="Configured poll cadence for the ingestion loop"),
    ]
    """
    Configured poll cadence for the ingestion loop
    """

    last_tick_at: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="lastTickAt"),
        pydantic.Field(
            alias="lastTickAt",
            description="Unix-epoch ms of the last tick (success or failure), or null pre-first-tick",
        ),
    ] = None
    """
    Unix-epoch ms of the last tick (success or failure), or null pre-first-tick
    """

    last_event_tx_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastEventTxHash"),
        pydantic.Field(
            alias="lastEventTxHash",
            description="Most recent tx hash whose log we ingested; null before any events have been seen this process",
        ),
    ] = None
    """
    Most recent tx hash whose log we ingested; null before any events have been seen this process
    """

    consecutive_failures: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="consecutiveFailures"),
        pydantic.Field(
            alias="consecutiveFailures",
            description="Count of tick failures since the last success; reset on each successful tick",
        ),
    ]
    """
    Count of tick failures since the last success; reset on each successful tick
    """

    recent_errors: typing_extensions.Annotated[
        typing.List[RecentIngestionError],
        FieldMetadata(alias="recentErrors"),
        pydantic.Field(
            alias="recentErrors",
            description="Ring buffer (newest first, max 10) of the most recent ingestion-loop errors. Cleared on a successful restart via /v1/admin/restart-ingestion.",
        ),
    ]
    """
    Ring buffer (newest first, max 10) of the most recent ingestion-loop errors. Cleared on a successful restart via /v1/admin/restart-ingestion.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
