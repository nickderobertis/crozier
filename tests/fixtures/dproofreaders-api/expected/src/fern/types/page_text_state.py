

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PageTextState(UniversalBaseModel):
    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The page text, current or original.
    """

    pagestate: typing.Optional[str] = pydantic.Field(default=None)
    """
    The page state, it is now in a 'temp' state since this is returned by save-as-in-progress or save-and-revert-to-original
    """

    saved: typing.Optional[bool] = pydantic.Field(default=None)
    """
    true if the page has been saved.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
