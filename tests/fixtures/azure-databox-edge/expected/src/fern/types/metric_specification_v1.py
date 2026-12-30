

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metric_dimension_v1 import MetricDimensionV1
from .metric_specification_v1aggregation_type import MetricSpecificationV1AggregationType
from .metric_specification_v1category import MetricSpecificationV1Category
from .metric_specification_v1supported_aggregation_types_item import MetricSpecificationV1SupportedAggregationTypesItem
from .metric_specification_v1supported_time_grain_types_item import MetricSpecificationV1SupportedTimeGrainTypesItem
from .metric_specification_v1unit import MetricSpecificationV1Unit


class MetricSpecificationV1(UniversalBaseModel):
    """
    Metric specification version 1.
    """

    aggregation_type: typing_extensions.Annotated[
        typing.Optional[MetricSpecificationV1AggregationType],
        FieldMetadata(alias="aggregationType"),
        pydantic.Field(alias="aggregationType", description="Metric aggregation type."),
    ] = None
    """
    Metric aggregation type.
    """

    category: typing.Optional[MetricSpecificationV1Category] = pydantic.Field(default=None)
    """
    Metric category.
    """

    dimensions: typing.Optional[typing.List[MetricDimensionV1]] = pydantic.Field(default=None)
    """
    Metric dimensions, other than default dimension which is resource.
    """

    display_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayDescription"),
        pydantic.Field(alias="displayDescription", description="Description of the metric to be displayed."),
    ] = None
    """
    Description of the metric to be displayed.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Display name of the metric."),
    ] = None
    """
    Display name of the metric.
    """

    fill_gap_with_zero: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fillGapWithZero"),
        pydantic.Field(alias="fillGapWithZero", description="Set true to fill the gaps with zero."),
    ] = None
    """
    Set true to fill the gaps with zero.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the metric.
    """

    resource_id_dimension_name_override: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resourceIdDimensionNameOverride"),
        pydantic.Field(alias="resourceIdDimensionNameOverride", description="Resource name override."),
    ] = None
    """
    Resource name override.
    """

    supported_aggregation_types: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricSpecificationV1SupportedAggregationTypesItem]],
        FieldMetadata(alias="supportedAggregationTypes"),
        pydantic.Field(alias="supportedAggregationTypes", description="Support metric aggregation type."),
    ] = None
    """
    Support metric aggregation type.
    """

    supported_time_grain_types: typing_extensions.Annotated[
        typing.Optional[typing.List[MetricSpecificationV1SupportedTimeGrainTypesItem]],
        FieldMetadata(alias="supportedTimeGrainTypes"),
        pydantic.Field(alias="supportedTimeGrainTypes", description="Support granularity of metrics."),
    ] = None
    """
    Support granularity of metrics.
    """

    unit: typing.Optional[MetricSpecificationV1Unit] = pydantic.Field(default=None)
    """
    Metric units.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
