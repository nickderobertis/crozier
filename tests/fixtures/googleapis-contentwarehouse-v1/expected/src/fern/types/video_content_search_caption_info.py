

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .video_content_search_asr_caption import VideoContentSearchAsrCaption


class VideoContentSearchCaptionInfo(UniversalBaseModel):
    """
    Contains transcript-level data about a video whether it comes from ASR or closed captions.
    """

    asr_caption: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoContentSearchAsrCaption]],
        FieldMetadata(alias="asrCaption"),
        pydantic.Field(alias="asrCaption"),
    ] = None
    saft_document: typing_extensions.Annotated[
        typing.Optional["NlpSaftDocument"], FieldMetadata(alias="saftDocument"), pydantic.Field(alias="saftDocument")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_saft_document import NlpSaftDocument

update_forward_refs(VideoContentSearchCaptionInfo, NlpSaftDocument=NlpSaftDocument)
