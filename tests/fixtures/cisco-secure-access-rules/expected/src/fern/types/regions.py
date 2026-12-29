

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .regions_results_inner import RegionsResultsInner


class Regions(UniversalBaseModel):
    """
    The information about the regions that you can apply to the traffic on internet access rules.
    """

    results: typing.Optional[typing.List[RegionsResultsInner]] = pydantic.Field(default=None)
    """
    The list of geolocation information for the continents and countries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
