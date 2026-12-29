

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .www_doc_info_related_images_thumb_type import WwwDocInfoRelatedImagesThumbType


class WwwDocInfoRelatedImages(UniversalBaseModel):
    """
    Return related images.
    """

    image_docid: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageDocid"), pydantic.Field(alias="imageDocid")
    ] = None
    thumb_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="thumbHeight"), pydantic.Field(alias="thumbHeight")
    ] = None
    thumb_type: typing_extensions.Annotated[
        typing.Optional[WwwDocInfoRelatedImagesThumbType],
        FieldMetadata(alias="thumbType"),
        pydantic.Field(alias="thumbType"),
    ] = None
    thumb_width: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="thumbWidth"), pydantic.Field(alias="thumbWidth")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
