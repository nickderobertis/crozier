

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_aware_crops_indexing import ContentAwareCropsIndexing
from .deep_crop_indexing import DeepCropIndexing
from .deep_crop_pixels import DeepCropPixels
from .image_base_thumbnail_metadata_type import ImageBaseThumbnailMetadataType


class ImageBaseThumbnailMetadata(UniversalBaseModel):
    """
    Next ID: 15
    """

    byte_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="byteSize"),
        pydantic.Field(alias="byteSize", description="the size of the stored thumbnail"),
    ] = None
    """
    the size of the stored thumbnail
    """

    crops: typing.Optional[ContentAwareCropsIndexing] = pydantic.Field(default=None)
    """
    SmartCrop crop-hints By default, this field is not populated.
    """

    deep_crop: typing_extensions.Annotated[
        typing.Optional[DeepCropIndexing],
        FieldMetadata(alias="deepCrop"),
        pydantic.Field(
            alias="deepCrop",
            description="DeepCrop crop-hints. Usage in thumbnails could be deprecated in favor or deep_crop_pixels (below). By default, this field is not populated.",
        ),
    ] = None
    """
    DeepCrop crop-hints. Usage in thumbnails could be deprecated in favor or deep_crop_pixels (below). By default, this field is not populated.
    """

    deep_crop_pixels: typing_extensions.Annotated[
        typing.Optional[DeepCropPixels],
        FieldMetadata(alias="deepCropPixels"),
        pydantic.Field(
            alias="deepCropPixels",
            description="DeepCrop signal in pixels, equivalent to deep_crop (above) but with pixels instead of percentages. By default, this field is not populated.",
        ),
    ] = None
    """
    DeepCrop signal in pixels, equivalent to deep_crop (above) but with pixels instead of percentages. By default, this field is not populated.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    the Amarna docid of the thumbnail
    """

    encrypted_docid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptedDocid"),
        pydantic.Field(alias="encryptedDocid", description="encrypted version of docid"),
    ] = None
    """
    encrypted version of docid
    """

    fprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    the fprint of the thumbnail
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    the height of the stored thumbnail
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(
            alias="mimeType", description='The mime_type of the thumbnail ("image/jpeg", "image/png", etc.).'
        ),
    ] = None
    """
    The mime_type of the thumbnail ("image/jpeg", "image/png", etc.).
    """

    original_height: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="originalHeight"), pydantic.Field(alias="originalHeight")
    ] = None
    original_width: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="originalWidth"),
        pydantic.Field(
            alias="originalWidth",
            description="Not populated by Amarna/image pipelines, ever. This was apparently introduced by a customer that wished to extend ThumbnailMetadata with this custom data.",
        ),
    ] = None
    """
    Not populated by Amarna/image pipelines, ever. This was apparently introduced by a customer that wished to extend ThumbnailMetadata with this custom data.
    """

    type: typing.Optional[ImageBaseThumbnailMetadataType] = None
    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    the width of the stored thumbnail
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
