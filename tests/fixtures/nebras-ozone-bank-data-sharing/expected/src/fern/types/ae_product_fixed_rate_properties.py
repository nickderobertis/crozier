

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_product_application_frequency import AeProductApplicationFrequency
from .ae_product_calculation_frequency import AeProductCalculationFrequency


class AeProductFixedRateProperties(UniversalBaseModel):
    """
    Properties of a fixed rate associated with all or part of a product.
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

    fixed_rate_end_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="FixedRateEndDate"),
        pydantic.Field(alias="FixedRateEndDate", description="End date for the fixed rate period."),
    ] = None
    """
    End date for the fixed rate period.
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
