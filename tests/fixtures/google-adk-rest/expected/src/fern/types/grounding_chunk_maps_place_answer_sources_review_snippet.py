

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grounding_chunk_maps_place_answer_sources_author_attribution import (
    GroundingChunkMapsPlaceAnswerSourcesAuthorAttribution,
)


class GroundingChunkMapsPlaceAnswerSourcesReviewSnippet(UniversalBaseModel):
    """
    Encapsulates a review snippet.
    """

    author_attribution: typing_extensions.Annotated[
        typing.Optional[GroundingChunkMapsPlaceAnswerSourcesAuthorAttribution],
        FieldMetadata(alias="authorAttribution"),
        pydantic.Field(alias="authorAttribution", description="This review's author."),
    ] = None
    """
    This review's author.
    """

    flag_content_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="flagContentUri"),
        pydantic.Field(alias="flagContentUri", description="A link where users can flag a problem with the review."),
    ] = None
    """
    A link where users can flag a problem with the review.
    """

    google_maps_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="googleMapsUri"),
        pydantic.Field(alias="googleMapsUri", description="A link to show the review on Google Maps."),
    ] = None
    """
    A link to show the review on Google Maps.
    """

    relative_publish_time_description: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="relativePublishTimeDescription"),
        pydantic.Field(
            alias="relativePublishTimeDescription",
            description="A string of formatted recent time, expressing the review time relative to the current time in a form appropriate for the language and country.",
        ),
    ] = None
    """
    A string of formatted recent time, expressing the review time relative to the current time in a form appropriate for the language and country.
    """

    review: typing.Optional[str] = pydantic.Field(default=None)
    """
    A reference representing this place review which may be used to look up this place review again.
    """

    review_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reviewId"),
        pydantic.Field(alias="reviewId", description="Id of the review referencing the place."),
    ] = None
    """
    Id of the review referencing the place.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the review.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
