

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_overrides_block_imagination import GoodocOverridesBlockImagination
from .goodoc_overrides_full_page_as_image import GoodocOverridesFullPageAsImage
from .goodoc_overrides_full_page_lineated import GoodocOverridesFullPageLineated
from .goodoc_overrides_full_page_skipped import GoodocOverridesFullPageSkipped
from .goodoc_overrides_page_break_before import GoodocOverridesPageBreakBefore
from .goodoc_overrides_style import GoodocOverridesStyle


class GoodocOverrides(UniversalBaseModel):
    """
    This message specifies structure "overrides" to apply: it can be used to force certain kinds of GoodocToHTML renderings of elements.
    """

    block_imagination: typing_extensions.Annotated[
        typing.Optional[GoodocOverridesBlockImagination],
        FieldMetadata(alias="blockImagination"),
        pydantic.Field(
            alias="blockImagination",
            description="For text blocks only: do not allow this block to be turned into an image when rendering, even if your algorithms want to do so:",
        ),
    ] = None
    """
    For text blocks only: do not allow this block to be turned into an image when rendering, even if your algorithms want to do so:
    """

    do_not_expand_graphic_box: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="doNotExpandGraphicBox"),
        pydantic.Field(
            alias="doNotExpandGraphicBox",
            description="For graphic blocks, we often expand the block a bit for rendering, to compensate for bad image segmentation. do_not_expand_graphic_box forces this behavior to be turned off.",
        ),
    ] = None
    """
    For graphic blocks, we often expand the block a bit for rendering, to compensate for bad image segmentation. do_not_expand_graphic_box forces this behavior to be turned off.
    """

    full_page_as_image: typing_extensions.Annotated[
        typing.Optional[GoodocOverridesFullPageAsImage],
        FieldMetadata(alias="fullPageAsImage"),
        pydantic.Field(
            alias="fullPageAsImage",
            description="For Pages only: explicitly specify whether or not this page should be rendered fully as an image",
        ),
    ] = None
    """
    For Pages only: explicitly specify whether or not this page should be rendered fully as an image
    """

    full_page_lineated: typing_extensions.Annotated[
        typing.Optional[GoodocOverridesFullPageLineated],
        FieldMetadata(alias="fullPageLineated"),
        pydantic.Field(
            alias="fullPageLineated",
            description='For Pages only: explicitly specify whether or not all text on this page should be treated as "LINEATED"',
        ),
    ] = None
    """
    For Pages only: explicitly specify whether or not all text on this page should be treated as "LINEATED"
    """

    full_page_skipped: typing_extensions.Annotated[
        typing.Optional[GoodocOverridesFullPageSkipped],
        FieldMetadata(alias="fullPageSkipped"),
        pydantic.Field(
            alias="fullPageSkipped",
            description="For Pages only: explicitly specify whether or not this page should be skipped.",
        ),
    ] = None
    """
    For Pages only: explicitly specify whether or not this page should be skipped.
    """

    need_not_suppress_photo: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="needNotSuppressPhoto"),
        pydantic.Field(
            alias="needNotSuppressPhoto",
            description="This GRAPHIC block's image can be shown even when GoodocToHTMLOptions.suppress_photos_with_this is specified.",
        ),
    ] = None
    """
    This GRAPHIC block's image can be shown even when GoodocToHTMLOptions.suppress_photos_with_this is specified.
    """

    page_break_before: typing_extensions.Annotated[
        typing.Optional[GoodocOverridesPageBreakBefore],
        FieldMetadata(alias="pageBreakBefore"),
        pydantic.Field(
            alias="pageBreakBefore",
            description="For blocks: explicitly specify whether or not this block should get a page-break before it.",
        ),
    ] = None
    """
    For blocks: explicitly specify whether or not this block should get a page-break before it.
    """

    style: typing.Optional[typing.List[GoodocOverridesStyle]] = None
    word_html: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="wordHtml"),
        pydantic.Field(alias="wordHtml", description="For Words only: replace the rendered HTML by this:"),
    ] = None
    """
    For Words only: replace the rendered HTML by this:
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
