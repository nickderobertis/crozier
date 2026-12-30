

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_legos_legos_annotations_set import VideoLegosLegosAnnotationsSet


class VideoLegosLegosAnnotationsSets(UniversalBaseModel):
    annotations_set: typing_extensions.Annotated[
        typing.Optional[typing.List[VideoLegosLegosAnnotationsSet]],
        FieldMetadata(alias="annotationsSet"),
        pydantic.Field(alias="annotationsSet"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
