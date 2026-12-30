

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Implementation(UniversalBaseModel):
    apply_js: typing.Optional[str] = pydantic.Field(default=None)
    """
    The Apply JS code is used to inject the extension onto the page
    """

    css: typing.Optional[str] = pydantic.Field(default=None)
    """
    Some extensions may not need any CSS because they inherit styles from the page itself. However, you can add additional styling here. This will be injected on the page through a <style> tag
    """

    html: typing.Optional[str] = pydantic.Field(default=None)
    """
    The html implementation of the field
    """

    reset_js: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reset JS is used to "clean up" after a extension. It's used in the editor, when changing field values or removing an existing extension. Reset JS should remove the element and any other side-effects
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
