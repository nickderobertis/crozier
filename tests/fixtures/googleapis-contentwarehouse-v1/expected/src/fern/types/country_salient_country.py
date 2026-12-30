

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CountrySalientCountry(UniversalBaseModel):
    """
    Salient Countries is an estimated probability (salience) of a doc to be relevant to a country. On this message, countries are represented as int32 (the format of this data is defined in i18n/identifiers/stableinternalregionconverter.cc). Salience is a value in range [0.0 - 1.0] in which 1.0 represents a high likelihood to be relevant to the country
    """

    compressed_salience: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="compressedSalience"), pydantic.Field(alias="compressedSalience")
    ] = None
    country_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None
    salience: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
