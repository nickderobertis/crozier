

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_cookie_same_site import HtmlrenderWebkitHeadlessProtoCookieSameSite


class HtmlrenderWebkitHeadlessProtoCookie(UniversalBaseModel):
    domain: typing.Optional[str] = None
    expiration: typing.Optional[float] = None
    http_only: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="httpOnly"), pydantic.Field(alias="httpOnly")
    ] = None
    name: typing.Optional[str] = None
    path: typing.Optional[str] = None
    same_site: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoCookieSameSite],
        FieldMetadata(alias="sameSite"),
        pydantic.Field(alias="sameSite"),
    ] = None
    secure: typing.Optional[bool] = None
    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
