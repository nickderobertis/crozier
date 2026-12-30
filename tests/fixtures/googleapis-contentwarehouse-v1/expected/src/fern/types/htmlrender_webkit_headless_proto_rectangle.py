

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .htmlrender_webkit_headless_proto_offset import HtmlrenderWebkitHeadlessProtoOffset


class HtmlrenderWebkitHeadlessProtoRectangle(UniversalBaseModel):
    bottom: typing.Optional[HtmlrenderWebkitHeadlessProtoOffset] = None
    left: typing.Optional[HtmlrenderWebkitHeadlessProtoOffset] = None
    right: typing.Optional[HtmlrenderWebkitHeadlessProtoOffset] = None
    top: typing.Optional[HtmlrenderWebkitHeadlessProtoOffset] = pydantic.Field(default=None)
    """
    A missing value for any field in this message means 'auto'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
