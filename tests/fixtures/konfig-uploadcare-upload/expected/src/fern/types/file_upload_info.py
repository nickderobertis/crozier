

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_info import ContentInfo
from .image_info import ImageInfo
from .legacy_video_info import LegacyVideoInfo
from .metadata import Metadata


class FileUploadInfo(UniversalBaseModel):
    """
    Information about an uploaded file.
    """

    uuid_: typing_extensions.Annotated[
        str, FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid", description="File's unique ID.")
    ]
    """
    File's unique ID.
    """

    file_id: str = pydantic.Field()
    """
    Same as `uuid`
    """

    size: int = pydantic.Field()
    """
    File's size in bytes.
    """

    total: int = pydantic.Field()
    """
    Same as `size`.
    """

    done: int = pydantic.Field()
    """
    Same as `size`.
    """

    original_filename: str = pydantic.Field()
    """
    Original file of the uploaded file.
    """

    filename: str = pydantic.Field()
    """
    Sanitized `original_filename`.
    """

    mime_type: str = pydantic.Field()
    """
    File's MIME-type.
    """

    image_info: typing.Optional[ImageInfo] = None
    video_info: typing.Optional[LegacyVideoInfo] = None
    content_info: typing.Optional[ContentInfo] = None
    metadata: typing.Optional[Metadata] = None
    is_image: bool = pydantic.Field()
    """
    True if the uploaded file is an image of a supported file format.
    """

    is_stored: bool = pydantic.Field()
    """
    True if the file has been marked as stored.
    """

    is_ready: bool = pydantic.Field()
    """
    True if the file is ready to be fetched from Uploadcare's CDN.
    """

    s3bucket: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3_bucket"),
        pydantic.Field(
            alias="s3_bucket",
            description="Name of an AWS S3 bucket where the file is stored. Only available if you associate a Foreign Storage Bucket with your project.",
        ),
    ] = None
    """
    Name of an AWS S3 bucket where the file is stored. Only available if you associate a Foreign Storage Bucket with your project.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
