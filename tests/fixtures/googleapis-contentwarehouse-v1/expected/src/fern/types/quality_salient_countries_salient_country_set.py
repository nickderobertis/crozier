

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_salient_countries_salient_country import QualitySalientCountriesSalientCountry


class QualitySalientCountriesSalientCountrySet(UniversalBaseModel):
    """
    Set of SalientCountry for a document.
    """

    packed_country: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="packedCountry"),
        pydantic.Field(alias="packedCountry", description="Packed Country and salience optimized for index storage"),
    ] = None
    """
    Packed Country and salience optimized for index storage
    """

    packed_salience: typing_extensions.Annotated[
        typing.Optional[typing.List[int]], FieldMetadata(alias="packedSalience"), pydantic.Field(alias="packedSalience")
    ] = None
    salient_country: typing_extensions.Annotated[
        typing.Optional[typing.List[QualitySalientCountriesSalientCountry]],
        FieldMetadata(alias="salientCountry"),
        pydantic.Field(alias="salientCountry"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
