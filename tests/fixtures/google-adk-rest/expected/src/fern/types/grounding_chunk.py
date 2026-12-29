

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .grounding_chunk_image import GroundingChunkImage
from .grounding_chunk_maps import GroundingChunkMaps
from .grounding_chunk_retrieved_context import GroundingChunkRetrievedContext
from .grounding_chunk_web import GroundingChunkWeb


class GroundingChunk(UniversalBaseModel):
    """
    A piece of evidence that supports a claim made by the model.

    This is used to show a citation for a claim made by the model. When grounding
    is enabled, the model returns a `GroundingChunk` that contains a reference to
    the source of the information.
    """

    image: typing.Optional[GroundingChunkImage] = pydantic.Field(default=None)
    """
    A grounding chunk from an image search result. See the `Image` message for details.
    """

    maps: typing.Optional[GroundingChunkMaps] = pydantic.Field(default=None)
    """
    A `Maps` chunk is a piece of evidence that comes from Google Maps.
    
          It contains information about a place, such as its name, address, and
          reviews. This is used to provide the user with rich, location-based
          information.
    """

    retrieved_context: typing_extensions.Annotated[
        typing.Optional[GroundingChunkRetrievedContext],
        FieldMetadata(alias="retrievedContext"),
        pydantic.Field(
            alias="retrievedContext",
            description="A grounding chunk from a data source retrieved by a retrieval tool, such as Vertex AI Search. See the `RetrievedContext` message for details",
        ),
    ] = None
    """
    A grounding chunk from a data source retrieved by a retrieval tool, such as Vertex AI Search. See the `RetrievedContext` message for details
    """

    web: typing.Optional[GroundingChunkWeb] = pydantic.Field(default=None)
    """
    A grounding chunk from a web page, typically from Google Search. See the `Web` message for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
