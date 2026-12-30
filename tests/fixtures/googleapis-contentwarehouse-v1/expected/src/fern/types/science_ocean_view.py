

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .science_ocean_view_country_view import ScienceOceanViewCountryView


class ScienceOceanView(UniversalBaseModel):
    """
    Describes the viewability of ocean content.
    """

    countryview: typing.Optional[typing.List[ScienceOceanViewCountryView]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
