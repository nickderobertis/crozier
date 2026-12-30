

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContentServiceV1SectionType(enum.StrEnum):
    """
    区块类型
    """

    SECTION_TYPE_UNSPECIFIED = "SECTION_TYPE_UNSPECIFIED"
    SECTION_TYPE_RICH_TEXT = "SECTION_TYPE_RICH_TEXT"
    SECTION_TYPE_MARKDOWN = "SECTION_TYPE_MARKDOWN"
    SECTION_TYPE_TITLE = "SECTION_TYPE_TITLE"
    SECTION_TYPE_IMAGE = "SECTION_TYPE_IMAGE"
    SECTION_TYPE_GALLERY = "SECTION_TYPE_GALLERY"
    SECTION_TYPE_VIDEO = "SECTION_TYPE_VIDEO"
    SECTION_TYPE_BUTTON = "SECTION_TYPE_BUTTON"
    SECTION_TYPE_DIVIDER = "SECTION_TYPE_DIVIDER"
    SECTION_TYPE_SPACER = "SECTION_TYPE_SPACER"
    SECTION_TYPE_CODE = "SECTION_TYPE_CODE"
    SECTION_TYPE_HTML = "SECTION_TYPE_HTML"
    SECTION_TYPE_FORM = "SECTION_TYPE_FORM"
    SECTION_TYPE_CAROUSEL = "SECTION_TYPE_CAROUSEL"
    SECTION_TYPE_CUSTOM = "SECTION_TYPE_CUSTOM"

    def visit(
        self,
        section_type_unspecified: typing.Callable[[], T_Result],
        section_type_rich_text: typing.Callable[[], T_Result],
        section_type_markdown: typing.Callable[[], T_Result],
        section_type_title: typing.Callable[[], T_Result],
        section_type_image: typing.Callable[[], T_Result],
        section_type_gallery: typing.Callable[[], T_Result],
        section_type_video: typing.Callable[[], T_Result],
        section_type_button: typing.Callable[[], T_Result],
        section_type_divider: typing.Callable[[], T_Result],
        section_type_spacer: typing.Callable[[], T_Result],
        section_type_code: typing.Callable[[], T_Result],
        section_type_html: typing.Callable[[], T_Result],
        section_type_form: typing.Callable[[], T_Result],
        section_type_carousel: typing.Callable[[], T_Result],
        section_type_custom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContentServiceV1SectionType.SECTION_TYPE_UNSPECIFIED:
            return section_type_unspecified()
        if self is ContentServiceV1SectionType.SECTION_TYPE_RICH_TEXT:
            return section_type_rich_text()
        if self is ContentServiceV1SectionType.SECTION_TYPE_MARKDOWN:
            return section_type_markdown()
        if self is ContentServiceV1SectionType.SECTION_TYPE_TITLE:
            return section_type_title()
        if self is ContentServiceV1SectionType.SECTION_TYPE_IMAGE:
            return section_type_image()
        if self is ContentServiceV1SectionType.SECTION_TYPE_GALLERY:
            return section_type_gallery()
        if self is ContentServiceV1SectionType.SECTION_TYPE_VIDEO:
            return section_type_video()
        if self is ContentServiceV1SectionType.SECTION_TYPE_BUTTON:
            return section_type_button()
        if self is ContentServiceV1SectionType.SECTION_TYPE_DIVIDER:
            return section_type_divider()
        if self is ContentServiceV1SectionType.SECTION_TYPE_SPACER:
            return section_type_spacer()
        if self is ContentServiceV1SectionType.SECTION_TYPE_CODE:
            return section_type_code()
        if self is ContentServiceV1SectionType.SECTION_TYPE_HTML:
            return section_type_html()
        if self is ContentServiceV1SectionType.SECTION_TYPE_FORM:
            return section_type_form()
        if self is ContentServiceV1SectionType.SECTION_TYPE_CAROUSEL:
            return section_type_carousel()
        if self is ContentServiceV1SectionType.SECTION_TYPE_CUSTOM:
            return section_type_custom()
