

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PseudoVideoDataTranscriptTimestamp(UniversalBaseModel):
    """
    Mapping of time/character correspondences. Used to map found snippets to the time and thumbnail nearest that snippet.
    """

    char_offset: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="CharOffset"), pydantic.Field(alias="CharOffset")
    ] = None
    confidence: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="Confidence"),
        pydantic.Field(alias="Confidence", description="quantized to values in range 0-127"),
    ] = None
    """
    quantized to values in range 0-127
    """

    time_offset: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="TimeOffset"), pydantic.Field(alias="TimeOffset")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
