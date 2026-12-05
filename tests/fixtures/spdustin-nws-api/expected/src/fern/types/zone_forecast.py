

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geometry_string import GeometryString
from .json_ld_context import JsonLdContext
from .zone_forecast_periods_item import ZoneForecastPeriodsItem


class ZoneForecast(UniversalBaseModel):
    """
    An object representing a zone area forecast.
    """

    context: typing_extensions.Annotated[
        typing.Optional[JsonLdContext], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ] = None
    geometry: typing.Optional[GeometryString] = None
    zone: typing.Optional[str] = pydantic.Field(default=None)
    """
    An API link to the zone this forecast is for.
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time this zone forecast product was published.
    """

    periods: typing.Optional[typing.List[ZoneForecastPeriodsItem]] = pydantic.Field(default=None)
    """
    An array of forecast periods.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
