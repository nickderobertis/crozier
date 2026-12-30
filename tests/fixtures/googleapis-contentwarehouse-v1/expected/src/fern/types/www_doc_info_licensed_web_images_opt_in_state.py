

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WwwDocInfoLicensedWebImagesOptInState(enum.StrEnum):
    """
    Indicates the web-master opt-in state of this image. This project is still in MVP stage, please contact us licensed-media-team@ before use.
    """

    IMAGES_OPTIN_NONE = "IMAGES_OPTIN_NONE"
    IMAGES_OPTIN_FULL = "IMAGES_OPTIN_FULL"
    PAGE_SNIPPET_CONTROL_SIZE_NONE = "PAGE_SNIPPET_CONTROL_SIZE_NONE"
    PAGE_SNIPPET_CONTROL_SIZE_STANDARD = "PAGE_SNIPPET_CONTROL_SIZE_STANDARD"
    PAGE_SNIPPET_CONTROL_SIZE_LARGE = "PAGE_SNIPPET_CONTROL_SIZE_LARGE"
    IMAGE_TAG_SNIPPET_CONTROL_SIZE_NONE = "IMAGE_TAG_SNIPPET_CONTROL_SIZE_NONE"
    IMAGE_TAG_SNIPPET_CONTROL_SIZE_STANDARD = "IMAGE_TAG_SNIPPET_CONTROL_SIZE_STANDARD"
    IMAGE_TAG_SNIPPET_CONTROL_SIZE_LARGE = "IMAGE_TAG_SNIPPET_CONTROL_SIZE_LARGE"

    def visit(
        self,
        images_optin_none: typing.Callable[[], T_Result],
        images_optin_full: typing.Callable[[], T_Result],
        page_snippet_control_size_none: typing.Callable[[], T_Result],
        page_snippet_control_size_standard: typing.Callable[[], T_Result],
        page_snippet_control_size_large: typing.Callable[[], T_Result],
        image_tag_snippet_control_size_none: typing.Callable[[], T_Result],
        image_tag_snippet_control_size_standard: typing.Callable[[], T_Result],
        image_tag_snippet_control_size_large: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WwwDocInfoLicensedWebImagesOptInState.IMAGES_OPTIN_NONE:
            return images_optin_none()
        if self is WwwDocInfoLicensedWebImagesOptInState.IMAGES_OPTIN_FULL:
            return images_optin_full()
        if self is WwwDocInfoLicensedWebImagesOptInState.PAGE_SNIPPET_CONTROL_SIZE_NONE:
            return page_snippet_control_size_none()
        if self is WwwDocInfoLicensedWebImagesOptInState.PAGE_SNIPPET_CONTROL_SIZE_STANDARD:
            return page_snippet_control_size_standard()
        if self is WwwDocInfoLicensedWebImagesOptInState.PAGE_SNIPPET_CONTROL_SIZE_LARGE:
            return page_snippet_control_size_large()
        if self is WwwDocInfoLicensedWebImagesOptInState.IMAGE_TAG_SNIPPET_CONTROL_SIZE_NONE:
            return image_tag_snippet_control_size_none()
        if self is WwwDocInfoLicensedWebImagesOptInState.IMAGE_TAG_SNIPPET_CONTROL_SIZE_STANDARD:
            return image_tag_snippet_control_size_standard()
        if self is WwwDocInfoLicensedWebImagesOptInState.IMAGE_TAG_SNIPPET_CONTROL_SIZE_LARGE:
            return image_tag_snippet_control_size_large()
