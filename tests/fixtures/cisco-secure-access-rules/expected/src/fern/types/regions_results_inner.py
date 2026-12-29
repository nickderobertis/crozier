

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .regions_results_inner_countries_inner import RegionsResultsInnerCountriesInner


class RegionsResultsInner(UniversalBaseModel):
    """
    The properties of the region.
    """

    continent_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="continentName"),
        pydantic.Field(alias="continentName", description="The name of the continent."),
    ] = None
    """
    The name of the continent.
    """

    countries: typing.Optional[typing.List[RegionsResultsInnerCountriesInner]] = pydantic.Field(default=None)
    """
    The list of countries in the continent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
