

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ZoneForecastPeriodsItem(UniversalBaseModel):
    number: int = pydantic.Field()
    """
    A sequential identifier number.
    """

    name: str = pydantic.Field()
    """
    A textual description of the period.
    """

    detailed_forecast: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="detailedForecast"),
        pydantic.Field(alias="detailedForecast", description="A detailed textual forecast for the period."),
    ]
    """
    A detailed textual forecast for the period.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
