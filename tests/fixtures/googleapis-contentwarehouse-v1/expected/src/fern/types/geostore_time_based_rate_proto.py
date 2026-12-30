

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .geostore_duration_based_rate_proto import GeostoreDurationBasedRateProto
from .geostore_time_schedule_proto import GeostoreTimeScheduleProto


class GeostoreTimeBasedRateProto(UniversalBaseModel):
    """
    A rate which applies based on the precise times of utilization. Defines a rate, as well as restrictions on the start and end times which must be satisfied in order to be eligible for the rate. See go/rate-schema for more details.
    """

    duration_based_rate: typing_extensions.Annotated[
        typing.Optional[typing.List[GeostoreDurationBasedRateProto]],
        FieldMetadata(alias="durationBasedRate"),
        pydantic.Field(
            alias="durationBasedRate",
            description="The rates for this rule. Each duration_based_rate defines the costs associated with a particular duration of a stay. There must be at least one rate with range_start_seconds set to 0 and there cannot be gaps between durations (i.e. there should be no interval uncovered between 0 and the largest range_end_seconds of any duration-based rate).",
        ),
    ] = None
    """
    The rates for this rule. Each duration_based_rate defines the costs associated with a particular duration of a stay. There must be at least one rate with range_start_seconds set to 0 and there cannot be gaps between durations (i.e. there should be no interval uncovered between 0 and the largest range_end_seconds of any duration-based rate).
    """

    tax_included: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="taxIncluded"),
        pydantic.Field(
            alias="taxIncluded",
            description="If true, tax is included in the prices in this rate. If false, additional taxes may apply.",
        ),
    ] = None
    """
    If true, tax is included in the prices in this rate. If false, additional taxes may apply.
    """

    valid_end_within: typing_extensions.Annotated[
        typing.Optional[GeostoreTimeScheduleProto],
        FieldMetadata(alias="validEndWithin"),
        pydantic.Field(alias="validEndWithin"),
    ] = None
    valid_start_within: typing_extensions.Annotated[
        typing.Optional[GeostoreTimeScheduleProto],
        FieldMetadata(alias="validStartWithin"),
        pydantic.Field(
            alias="validStartWithin",
            description="Time period during which utilization of this rate must start in order to be eligible for the rate. If not set, there is no restriction on the time when the utilization starts.",
        ),
    ] = None
    """
    Time period during which utilization of this rate must start in order to be eligible for the rate. If not set, there is no restriction on the time when the utilization starts.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(GeostoreTimeBasedRateProto)
