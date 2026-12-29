

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_vesper_moving_thumbnail import DrishtiVesperMovingThumbnail
from .drishti_vesper_thumbnail import DrishtiVesperThumbnail


class DrishtiVesperVideoThumbnail(UniversalBaseModel):
    """
    Video level container for thumbnail with its attributes, e.g., timestamp, id, quality scores, annotations, or features.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Video id.
    """

    moving_thumbnails: typing_extensions.Annotated[
        typing.Optional[typing.List[DrishtiVesperMovingThumbnail]],
        FieldMetadata(alias="movingThumbnails"),
        pydantic.Field(alias="movingThumbnails"),
    ] = None
    thumbnails: typing.Optional[typing.List[DrishtiVesperThumbnail]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
