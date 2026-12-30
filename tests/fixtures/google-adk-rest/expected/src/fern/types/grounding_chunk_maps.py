

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grounding_chunk_maps_place_answer_sources import GroundingChunkMapsPlaceAnswerSources
from .grounding_chunk_maps_route import GroundingChunkMapsRoute


class GroundingChunkMaps(UniversalBaseModel):
    """
    A `Maps` chunk is a piece of evidence that comes from Google Maps.

    It contains information about a place, such as its name, address, and reviews.
    This is used to provide the user with rich, location-based information.
    """

    place_answer_sources: typing_extensions.Annotated[
        typing.Optional[GroundingChunkMapsPlaceAnswerSources],
        FieldMetadata(alias="placeAnswerSources"),
        pydantic.Field(
            alias="placeAnswerSources",
            description="The sources that were used to generate the place answer.\n\n      This includes review snippets and photos that were used to generate the\n      answer, as well as URIs to flag content.",
        ),
    ] = None
    """
    The sources that were used to generate the place answer.
    
          This includes review snippets and photos that were used to generate the
          answer, as well as URIs to flag content.
    """

    place_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="placeId"),
        pydantic.Field(
            alias="placeId",
            description="This Place's resource name, in `places/{place_id}` format.\n\n      This can be used to look up the place in the Google Maps API.",
        ),
    ] = None
    """
    This Place's resource name, in `places/{place_id}` format.
    
          This can be used to look up the place in the Google Maps API.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The text of the place answer.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the place.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URI of the place.
    """

    route: typing.Optional[GroundingChunkMapsRoute] = pydantic.Field(default=None)
    """
    Output only. Route information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
