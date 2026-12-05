

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quantitative_value_quality_control import QuantitativeValueQualityControl
from .unit_of_measure import UnitOfMeasure


class QuantitativeValue(UniversalBaseModel):
    """
    A structured value representing a measurement and its unit of measure. This object is a slighly modified version of the schema.org definition at https://schema.org/QuantitativeValue
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    A measured value
    """

    max_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxValue"),
        pydantic.Field(alias="maxValue", description="The maximum value of a range of measured values"),
    ] = None
    """
    The maximum value of a range of measured values
    """

    min_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="minValue"),
        pydantic.Field(alias="minValue", description="The minimum value of a range of measured values"),
    ] = None
    """
    The minimum value of a range of measured values
    """

    unit_code: typing_extensions.Annotated[
        typing.Optional[UnitOfMeasure], FieldMetadata(alias="unitCode"), pydantic.Field(alias="unitCode")
    ] = None
    quality_control: typing_extensions.Annotated[
        typing.Optional[QuantitativeValueQualityControl],
        FieldMetadata(alias="qualityControl"),
        pydantic.Field(
            alias="qualityControl",
            description="For values in observation records, the quality control flag from the MADIS system. The definitions of these flags can be found at https://madis.ncep.noaa.gov/madis_sfc_qc_notes.shtml",
        ),
    ] = None
    """
    For values in observation records, the quality control flag from the MADIS system. The definitions of these flags can be found at https://madis.ncep.noaa.gov/madis_sfc_qc_notes.shtml
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
