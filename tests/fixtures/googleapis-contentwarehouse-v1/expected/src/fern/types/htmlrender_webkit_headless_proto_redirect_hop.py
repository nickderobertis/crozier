

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .htmlrender_webkit_headless_proto_redirect_hop_type import HtmlrenderWebkitHeadlessProtoRedirectHopType


class HtmlrenderWebkitHeadlessProtoRedirectHop(UniversalBaseModel):
    type: typing.Optional[HtmlrenderWebkitHeadlessProtoRedirectHopType] = None
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The redirect target url.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
