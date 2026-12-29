

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_mustang_image_link_selection_info import ImageMustangImageLinkSelectionInfo


class ImageSearchImageSelectionInfo(UniversalBaseModel):
    image_link_selection_info: typing_extensions.Annotated[
        typing.Optional[ImageMustangImageLinkSelectionInfo],
        FieldMetadata(alias="imageLinkSelectionInfo"),
        pydantic.Field(alias="imageLinkSelectionInfo", description="Image Selection Info."),
    ] = None
    """
    Image Selection Info.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The image URL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
