

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .quality_webanswers_video_transcript_annotations import QualityWebanswersVideoTranscriptAnnotations


class QualityWebanswersTranscriptAnnotations(UniversalBaseModel):
    """
    Wraps other annotations that are run over auto-generated video captions.
    """

    video_transcript_annotations: typing_extensions.Annotated[
        typing.Optional[typing.List[QualityWebanswersVideoTranscriptAnnotations]],
        FieldMetadata(alias="videoTranscriptAnnotations"),
        pydantic.Field(alias="videoTranscriptAnnotations"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(QualityWebanswersTranscriptAnnotations)
