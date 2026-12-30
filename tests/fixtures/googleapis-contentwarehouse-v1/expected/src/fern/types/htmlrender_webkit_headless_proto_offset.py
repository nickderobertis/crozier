

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .htmlrender_webkit_headless_proto_offset_unit import HtmlrenderWebkitHeadlessProtoOffsetUnit


class HtmlrenderWebkitHeadlessProtoOffset(UniversalBaseModel):
    unit: typing.Optional[HtmlrenderWebkitHeadlessProtoOffsetUnit] = None
    value: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
