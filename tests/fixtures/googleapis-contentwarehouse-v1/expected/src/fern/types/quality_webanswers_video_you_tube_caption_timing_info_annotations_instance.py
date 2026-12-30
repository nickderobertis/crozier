

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityWebanswersVideoYouTubeCaptionTimingInfoAnnotationsInstance(UniversalBaseModel):
    """
    Byte-offset and timing information in videos. In CompositeDoc, we will store the instance per sentence.
    """

    begin: typing.Optional[int] = pydantic.Field(default=None)
    """
    Byte offsets in HTML. begin is inclusive and end is exclusive.
    """

    end: typing.Optional[int] = None
    video_begin_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="videoBeginMs"), pydantic.Field(alias="videoBeginMs")
    ] = None
    video_end_ms: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="videoEndMs"), pydantic.Field(alias="videoEndMs")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
