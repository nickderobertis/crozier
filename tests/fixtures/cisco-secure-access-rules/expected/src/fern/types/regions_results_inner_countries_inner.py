

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RegionsResultsInnerCountriesInner(UniversalBaseModel):
    """
    The properties of the country. Includes the country name and code.
    """

    country_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryName"),
        pydantic.Field(alias="countryName", description="The name of the country."),
    ] = None
    """
    The name of the country.
    """

    country_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countryCode"),
        pydantic.Field(alias="countryCode", description="The two-character code for the country."),
    ] = None
    """
    The two-character code for the country.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
