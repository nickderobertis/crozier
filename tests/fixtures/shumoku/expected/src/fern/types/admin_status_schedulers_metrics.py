

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminStatusSchedulersMetrics(UniversalBaseModel):
    running: bool
    active_polls: typing_extensions.Annotated[
        int, FieldMetadata(alias="activePolls"), pydantic.Field(alias="activePolls")
    ]
    queued_polls: typing_extensions.Annotated[
        int, FieldMetadata(alias="queuedPolls"), pydantic.Field(alias="queuedPolls")
    ]
    topology_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="topologyCount"), pydantic.Field(alias="topologyCount")
    ]
    watched_topologies: typing_extensions.Annotated[
        int, FieldMetadata(alias="watchedTopologies"), pydantic.Field(alias="watchedTopologies")
    ]
    in_flight_topologies: typing_extensions.Annotated[
        int, FieldMetadata(alias="inFlightTopologies"), pydantic.Field(alias="inFlightTopologies")
    ]
    fast_interval_ms: typing_extensions.Annotated[
        int, FieldMetadata(alias="fastIntervalMs"), pydantic.Field(alias="fastIntervalMs")
    ]
    slow_interval_ms: typing_extensions.Annotated[
        int, FieldMetadata(alias="slowIntervalMs"), pydantic.Field(alias="slowIntervalMs")
    ]
    concurrency_limit: typing_extensions.Annotated[
        int, FieldMetadata(alias="concurrencyLimit"), pydantic.Field(alias="concurrencyLimit")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
