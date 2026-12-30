

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .drishti_vesper_encoded_thumbnail_encoding_type import DrishtiVesperEncodedThumbnailEncodingType


class DrishtiVesperEncodedThumbnail(UniversalBaseModel):
    """
    The attributes of encoded thumbnail images. Next id: 10.
    """

    byte_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="byteSize"),
        pydantic.Field(
            alias="byteSize",
            description="Image size in bytes. Meaningful when contents are not stored inline (e.g., via `image_blob_id`).",
        ),
    ] = None
    """
    Image size in bytes. Meaningful when contents are not stored inline (e.g., via `image_blob_id`).
    """

    crc32c: typing.Optional[int] = pydantic.Field(default=None)
    """
    CRC-32 checksum of the image bytes. Can be used for data integrity check.
    """

    encoding_quality: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="encodingQuality"),
        pydantic.Field(alias="encodingQuality", description="JPEG/WEBP quality factor in range [0,100]."),
    ] = None
    """
    JPEG/WEBP quality factor in range [0,100].
    """

    encoding_type: typing_extensions.Annotated[
        typing.Optional[DrishtiVesperEncodedThumbnailEncodingType],
        FieldMetadata(alias="encodingType"),
        pydantic.Field(alias="encodingType", description="Image encoding type."),
    ] = None
    """
    Image encoding type.
    """

    height: typing.Optional[int] = None
    image_blob_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageBlobId"),
        pydantic.Field(
            alias="imageBlobId",
            description="The Blob ID of the thumbnail image in the Blobstore. We recommend absolute IDs with universe prefix if this field is passed across systems. The owner of this blob is also responsible for data Wipeout compliance.",
        ),
    ] = None
    """
    The Blob ID of the thumbnail image in the Blobstore. We recommend absolute IDs with universe prefix if this field is passed across systems. The owner of this blob is also responsible for data Wipeout compliance.
    """

    image_bytes: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageBytes"),
        pydantic.Field(
            alias="imageBytes",
            description="Encoded thumbnail bytes. Prefer this over `image_string` as we are not supposed to store image bytes in a proto string field.",
        ),
    ] = None
    """
    Encoded thumbnail bytes. Prefer this over `image_string` as we are not supposed to store image bytes in a proto string field.
    """

    image_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageString"),
        pydantic.Field(alias="imageString", description="Please migrate to `image_bytes`."),
    ] = None
    """
    Please migrate to `image_bytes`.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Thumbnail resolution.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
