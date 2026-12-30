

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HtmlrenderWebkitHeadlessProtoBox(UniversalBaseModel):
    """
    A simple 2D box represented by an (x, y) coordinate, a width, and a height. Coordinates are in pixels.
    """

    height: typing.Optional[int] = None
    width: typing.Optional[int] = None
    x: typing.Optional[int] = pydantic.Field(default=None)
    """
    on horizontal axis
    """

    y: typing.Optional[int] = pydantic.Field(default=None)
    """
    on vertical axis
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
