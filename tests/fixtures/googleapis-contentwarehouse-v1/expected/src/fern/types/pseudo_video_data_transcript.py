

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pseudo_video_data_transcript_timestamp import PseudoVideoDataTranscriptTimestamp


class PseudoVideoDataTranscript(UniversalBaseModel):
    """
    A time-coded transcription of the document's audio track.
    """

    text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Text"),
        pydantic.Field(alias="Text", description="The complete transcription text."),
    ] = None
    """
    The complete transcription text.
    """

    timestamp: typing.Optional[typing.List[PseudoVideoDataTranscriptTimestamp]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
