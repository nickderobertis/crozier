

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseHtmlOptions(UniversalBaseModel):
    make_all_elements_visible: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Make all HTML elements visible during parsing
    """

    remove_fixed_elements: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Remove fixed position elements from HTML
    """

    remove_navigation_elements: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Remove navigation elements from HTML
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
