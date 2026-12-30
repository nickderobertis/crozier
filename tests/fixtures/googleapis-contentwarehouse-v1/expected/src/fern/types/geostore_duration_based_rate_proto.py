

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class GeostoreDurationBasedRateProto(UniversalBaseModel):
    """
    A single cost which will apply based on the duration of utilization. The cost may apply once, or repeatedly on some interval, to account for the total utilization. If the duration expressed by range_start_seconds and range_end_seconds do not cover the entire duration of the utilization (i.e. from 0 to some time greater than the total utilization time), this must be combined with other DurationBasedRateProtos such that the entire duration of the utilization is accounted for. See go/rate-schema for more details.
    """

    is_free: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isFree"),
        pydantic.Field(
            alias="isFree",
            description="If true, represents that the rate is free; i.e. the price is 0 in any currency. If this is true, price must be empty.",
        ),
    ] = None
    """
    If true, represents that the rate is free; i.e. the price is 0 in any currency. If this is true, price must be empty.
    """

    periodicity_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="periodicitySeconds"),
        pydantic.Field(
            alias="periodicitySeconds",
            description="The billable unit of the rate; i.e. after having utilized the service for exactly periodicity_seconds, the total cost should increase by ‘price’. For example, if the rate expresses a price per hour, then periodicity_seconds should be set to 3600. If this is unset, then the rate does not vary based on duration, and price represents a flat cost. May only be set if price is nonempty.",
        ),
    ] = None
    """
    The billable unit of the rate; i.e. after having utilized the service for exactly periodicity_seconds, the total cost should increase by ‘price’. For example, if the rate expresses a price per hour, then periodicity_seconds should be set to 3600. If this is unset, then the rate does not vary based on duration, and price represents a flat cost. May only be set if price is nonempty.
    """

    price: typing.Optional[typing.List["FreebaseTopic"]] = pydantic.Field(default=None)
    """
    The total price, in each applicable currency, of utilizing the service for periodicity_seconds, or for the entire duration expressed by range_start_seconds and range_end_seconds if periodicity_seconds is 0. Each entry should have an ID of /measurement_unit/money_value and consist of two properties: one with an ID of /measurement_unit/money_value/amount and a float value with the amount, and another with the ID /measurement_unit/money_value/currency and an ID value with the MID of the proper currency. May only be set if is_free is false.
    """

    range_end_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rangeEndSeconds"),
        pydantic.Field(
            alias="rangeEndSeconds",
            description="Upper bound for durations to match, exclusive. Unset implies indefinite.",
        ),
    ] = None
    """
    Upper bound for durations to match, exclusive. Unset implies indefinite.
    """

    range_start_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rangeStartSeconds"),
        pydantic.Field(
            alias="rangeStartSeconds",
            description="Lower bound for durations to match, inclusive. Required; a value of 0 expresses that the price applies from the start of the utilization period.",
        ),
    ] = None
    """
    Lower bound for durations to match, inclusive. Required; a value of 0 expresses that the price applies from the start of the utilization period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .freebase_nested_struct import FreebaseNestedStruct
from .freebase_property_value import FreebasePropertyValue
from .freebase_topic import FreebaseTopic
from .freebase_value import FreebaseValue

update_forward_refs(
    GeostoreDurationBasedRateProto,
    FreebaseNestedStruct=FreebaseNestedStruct,
    FreebasePropertyValue=FreebasePropertyValue,
    FreebaseTopic=FreebaseTopic,
    FreebaseValue=FreebaseValue,
)
