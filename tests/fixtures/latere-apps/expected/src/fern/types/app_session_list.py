

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app_session import AppSession


class AppSessionList(UniversalBaseModel):
    has_more: bool = pydantic.Field()
    """
    Whether a page follows this one.
    """

    items: typing.List[AppSession]
    next_cursor: str = pydantic.Field()
    """
    The `cursor` of the next page. Null when `has_more` is false.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
