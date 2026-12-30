

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangeType(enum.StrEnum):
    """
    The type of this change.
    - Changes of type 'attribute' have required fields 'selector' and 'attributes'
    - Changes of type 'custom_code' have required field 'value'
    - Changes of type 'custom_css' have required field 'value'
    - Changes of type 'extension' have required field 'extension_id'
    - Changes of type 'insert_html' have required field 'selector'
    - Changes of type 'insert_image' have required field 'selector'
    - Changes of type 'redirect' have required fields 'destination', 'preserve_parameters', and 'allow_additional_redirect'
    """

    ATTRIBUTE = "attribute"
    CUSTOM_CODE = "custom_code"
    CUSTOM_CSS = "custom_css"
    EXTENSION = "extension"
    INSERT_HTML = "insert_html"
    INSERT_IMAGE = "insert_image"
    REDIRECT = "redirect"

    def visit(
        self,
        attribute: typing.Callable[[], T_Result],
        custom_code: typing.Callable[[], T_Result],
        custom_css: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        insert_html: typing.Callable[[], T_Result],
        insert_image: typing.Callable[[], T_Result],
        redirect: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChangeType.ATTRIBUTE:
            return attribute()
        if self is ChangeType.CUSTOM_CODE:
            return custom_code()
        if self is ChangeType.CUSTOM_CSS:
            return custom_css()
        if self is ChangeType.EXTENSION:
            return extension()
        if self is ChangeType.INSERT_HTML:
            return insert_html()
        if self is ChangeType.INSERT_IMAGE:
            return insert_image()
        if self is ChangeType.REDIRECT:
            return redirect()
