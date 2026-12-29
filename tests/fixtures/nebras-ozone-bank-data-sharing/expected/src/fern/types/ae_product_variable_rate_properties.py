

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_duration import AeDuration
from .ae_product_application_frequency import AeProductApplicationFrequency
from .ae_product_calculation_frequency import AeProductCalculationFrequency


class AeProductVariableRateProperties(UniversalBaseModel):
    """
    Properties of a variable rate associated with all or part of a product.
    """

    description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Description"),
        pydantic.Field(alias="Description", description="Description of the rate."),
    ] = None
    """
    Description of the rate.
    """

    rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Rate"),
        pydantic.Field(alias="Rate", description="Value of the rate."),
    ] = None
    """
    Value of the rate.
    """

    bench_mark: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BenchMark"),
        pydantic.Field(alias="BenchMark", description="Rate benchmark."),
    ] = None
    """
    Rate benchmark.
    """

    bench_mark_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="BenchMarkRate"),
        pydantic.Field(alias="BenchMarkRate", description="Benchmark rate value."),
    ] = None
    """
    Benchmark rate value.
    """

    margin: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="Margin"),
        pydantic.Field(alias="Margin", description="Margin added to the base rate to determine the effective rate"),
    ] = None
    """
    Margin added to the base rate to determine the effective rate
    """

    rate_review_frequency: typing_extensions.Annotated[
        typing.Optional[AeDuration],
        FieldMetadata(alias="RateReviewFrequency"),
        pydantic.Field(alias="RateReviewFrequency"),
    ] = None
    rate_review_next_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="RateReviewNextDate"),
        pydantic.Field(alias="RateReviewNextDate", description="Date for next review of the rate."),
    ] = None
    """
    Date for next review of the rate.
    """

    calculation_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductCalculationFrequency],
        FieldMetadata(alias="CalculationFrequency"),
        pydantic.Field(alias="CalculationFrequency"),
    ] = None
    application_frequency: typing_extensions.Annotated[
        typing.Optional[AeProductApplicationFrequency],
        FieldMetadata(alias="ApplicationFrequency"),
        pydantic.Field(alias="ApplicationFrequency"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
