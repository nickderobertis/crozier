

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudDocumentaiV1DocumentPageImage(UniversalBaseModel):
    """
    Rendered image contents for this page.
    """

    content: typing.Optional[str] = pydantic.Field(default=None)
    """
    Raw byte content of the image.
    """

    height: typing.Optional[int] = pydantic.Field(default=None)
    """
    Height of the image in pixels.
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(
            alias="mimeType",
            description="Encoding [media type (MIME type)](https://www.iana.org/assignments/media-types/media-types.xhtml) for the image.",
        ),
    ] = None
    """
    Encoding [media type (MIME type)](https://www.iana.org/assignments/media-types/media-types.xhtml) for the image.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    Width of the image in pixels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
