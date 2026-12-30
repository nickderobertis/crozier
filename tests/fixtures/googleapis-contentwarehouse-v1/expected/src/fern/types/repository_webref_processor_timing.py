

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .repository_webref_processor_counter import RepositoryWebrefProcessorCounter


class RepositoryWebrefProcessorTiming(UniversalBaseModel):
    """
    Processor timings as produced by NestedPerfCounter, see google3/repository/webref/base/nested-perf-counter.h.
    """

    cpu_instructions: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cpuInstructions"),
        pydantic.Field(alias="cpuInstructions", description="Cpu instructions spent."),
    ] = None
    """
    Cpu instructions spent.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string identifying the processor timing context.
    """

    processor_counters: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefProcessorCounter]],
        FieldMetadata(alias="processorCounters"),
        pydantic.Field(
            alias="processorCounters",
            description="Document counters defined by processors. A processor can add and increment counters with NestedPerfCounter::IncrementCounterBy. See go/webref-annotator-metrics.",
        ),
    ] = None
    """
    Document counters defined by processors. A processor can add and increment counters with NestedPerfCounter::IncrementCounterBy. See go/webref-annotator-metrics.
    """

    processor_timings: typing_extensions.Annotated[
        typing.Optional[typing.List["RepositoryWebrefProcessorTiming"]],
        FieldMetadata(alias="processorTimings"),
        pydantic.Field(
            alias="processorTimings", description="Nested measurements, see NestedPerfCounter::ScopedPerfCounter."
        ),
    ] = None
    """
    Nested measurements, see NestedPerfCounter::ScopedPerfCounter.
    """

    wall_time_ns: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="wallTimeNs"),
        pydantic.Field(alias="wallTimeNs", description="Wall time (in nanoseconds)."),
    ] = None
    """
    Wall time (in nanoseconds).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefProcessorTiming)
