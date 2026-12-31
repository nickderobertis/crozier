

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Image(UniversalBaseModel):
    """
    An application image for this CNAB bundle
    """

    image: str = pydantic.Field()
    """
    A resolvable reference to the image
    """

    image_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageType"),
        pydantic.Field(alias="imageType", description="The type of image"),
    ] = None
    """
    The type of image
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of the purpose of this image
    """

    content_digest: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentDigest"),
        pydantic.Field(alias="contentDigest", description="A cryptographic hash digest of the image contents"),
    ] = None
    """
    A cryptographic hash digest of the image contents
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    The image size in bytes
    """

    media_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mediaType"),
        pydantic.Field(alias="mediaType", description="The media type of the image"),
    ] = None
    """
    The media type of the image
    """

    labels: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Key/value pairs for identifying attributes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
