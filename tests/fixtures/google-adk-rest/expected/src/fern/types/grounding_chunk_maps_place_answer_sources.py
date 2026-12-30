

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grounding_chunk_maps_place_answer_sources_review_snippet import GroundingChunkMapsPlaceAnswerSourcesReviewSnippet


class GroundingChunkMapsPlaceAnswerSources(UniversalBaseModel):
    """
    The sources that were used to generate the place answer.

    This includes review snippets and photos that were used to generate the
    answer, as well as URIs to flag content.
    """

    review_snippet: typing_extensions.Annotated[
        typing.Optional[typing.List[GroundingChunkMapsPlaceAnswerSourcesReviewSnippet]],
        FieldMetadata(alias="reviewSnippet"),
        pydantic.Field(alias="reviewSnippet", description="Snippets of reviews that were used to generate the answer."),
    ] = None
    """
    Snippets of reviews that were used to generate the answer.
    """

    flag_content_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="flagContentUri"),
        pydantic.Field(
            alias="flagContentUri", description="A link where users can flag a problem with the generated answer."
        ),
    ] = None
    """
    A link where users can flag a problem with the generated answer.
    """

    review_snippets: typing_extensions.Annotated[
        typing.Optional[typing.List[GroundingChunkMapsPlaceAnswerSourcesReviewSnippet]],
        FieldMetadata(alias="reviewSnippets"),
        pydantic.Field(
            alias="reviewSnippets", description="Snippets of reviews that were used to generate the answer."
        ),
    ] = None
    """
    Snippets of reviews that were used to generate the answer.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
