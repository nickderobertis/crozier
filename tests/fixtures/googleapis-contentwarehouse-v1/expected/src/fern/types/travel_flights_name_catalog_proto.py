

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .travel_flights_name_catalog_entry import TravelFlightsNameCatalogEntry


class TravelFlightsNameCatalogProto(UniversalBaseModel):
    name: typing.Optional[typing.List[TravelFlightsNameCatalogEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
