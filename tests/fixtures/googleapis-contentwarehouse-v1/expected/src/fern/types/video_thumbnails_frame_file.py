

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoThumbnailsFrameFile(UniversalBaseModel):
    """
    Individual video frame saved in an image file.
    """

    filename: typing.Optional[str] = None
    height: typing.Optional[int] = None
    ms_offset: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="msOffset"), pydantic.Field(alias="msOffset")
    ] = None
    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
