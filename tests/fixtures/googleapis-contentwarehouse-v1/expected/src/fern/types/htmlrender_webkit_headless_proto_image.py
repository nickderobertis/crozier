

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_box import HtmlrenderWebkitHeadlessProtoBox


class HtmlrenderWebkitHeadlessProtoImage(UniversalBaseModel):
    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    The binary image data, stored in a format decided by the application and a particular RenderService implementation.
    """

    height: typing.Optional[int] = None
    page_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageNumber"),
        pydantic.Field(
            alias="pageNumber", description="The page number if this is an image of a page from a print-mode rendering."
        ),
    ] = None
    """
    The page number if this is an image of a page from a print-mode rendering.
    """

    viewport: typing.Optional[HtmlrenderWebkitHeadlessProtoBox] = pydantic.Field(default=None)
    """
    The viewport from which this image was generated. This is relative to the upper left of the page's document.
    """

    width: typing.Optional[int] = pydantic.Field(default=None)
    """
    The width and height of the image stored in the data field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
