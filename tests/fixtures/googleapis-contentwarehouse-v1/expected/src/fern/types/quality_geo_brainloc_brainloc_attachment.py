

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityGeoBrainlocBrainlocAttachment(UniversalBaseModel):
    """
    Compressed version of quality_geo_brainloc.goldmine.BrainlocAnnotation for indexing. (See BrainlocAnnotation for detailed documentation.) Next ID: 10
    """

    brainloc_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="brainlocVersion"), pydantic.Field(alias="brainlocVersion")
    ] = None
    top_cities_raw_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topCitiesRawScores"),
        pydantic.Field(alias="topCitiesRawScores"),
    ] = None
    top_cities_vocab_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topCitiesVocabIds"),
        pydantic.Field(
            alias="topCitiesVocabIds",
            description="Compressed top locations and their scores. *Locations are stored using their model vocab IDs. *Location scores are stored using 14 bits of precision (2 bytes).",
        ),
    ] = None
    """
    Compressed top locations and their scores. *Locations are stored using their model vocab IDs. *Location scores are stored using 14 bits of precision (2 bytes).
    """

    top_counties_raw_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topCountiesRawScores"),
        pydantic.Field(alias="topCountiesRawScores"),
    ] = None
    top_counties_vocab_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topCountiesVocabIds"),
        pydantic.Field(alias="topCountiesVocabIds"),
    ] = None
    top_countries_raw_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topCountriesRawScores"),
        pydantic.Field(alias="topCountriesRawScores"),
    ] = None
    top_countries_vocab_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topCountriesVocabIds"),
        pydantic.Field(alias="topCountriesVocabIds"),
    ] = None
    top_states_raw_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topStatesRawScores"),
        pydantic.Field(alias="topStatesRawScores"),
    ] = None
    top_states_vocab_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="topStatesVocabIds"),
        pydantic.Field(alias="topStatesVocabIds"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
