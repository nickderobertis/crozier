

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .segment import Segment


class GroundingSupport(UniversalBaseModel):
    """
    Grounding support.
    """

    confidence_scores: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="confidenceScores"),
        pydantic.Field(
            alias="confidenceScores",
            description="Confidence score of the support references.\n\n      Ranges from 0 to 1. 1 is the most confident. This list must have the\n      same size as the grounding_chunk_indices.",
        ),
    ] = None
    """
    Confidence score of the support references.
    
          Ranges from 0 to 1. 1 is the most confident. This list must have the
          same size as the grounding_chunk_indices.
    """

    grounding_chunk_indices: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="groundingChunkIndices"),
        pydantic.Field(
            alias="groundingChunkIndices",
            description="A list of indices (into 'grounding_chunk') specifying the\n      citations associated with the claim. For instance [1,3,4] means that\n      grounding_chunk[1], grounding_chunk[3], grounding_chunk[4] are the\n      retrieved content attributed to the claim.",
        ),
    ] = None
    """
    A list of indices (into 'grounding_chunk') specifying the
          citations associated with the claim. For instance [1,3,4] means that
          grounding_chunk[1], grounding_chunk[3], grounding_chunk[4] are the
          retrieved content attributed to the claim.
    """

    segment: typing.Optional[Segment] = pydantic.Field(default=None)
    """
    Segment of the content this support belongs to.
    """

    rendered_parts: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="renderedParts"),
        pydantic.Field(
            alias="renderedParts",
            description="Indices into the `rendered_parts` field of the `GroundingMetadata` message. These indices specify which rendered parts are associated with this support message.",
        ),
    ] = None
    """
    Indices into the `rendered_parts` field of the `GroundingMetadata` message. These indices specify which rendered parts are associated with this support message.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
