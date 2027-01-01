

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LegaltagsDto(UniversalBaseModel):
    legaltags: typing.List[str] = pydantic.Field()
    """
    List of legal tags
    """

    other_relevant_data_countries: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="otherRelevantDataCountries"),
        pydantic.Field(
            alias="otherRelevantDataCountries", description="List of other countries involved in legal tags"
        ),
    ]
    """
    List of other countries involved in legal tags
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
