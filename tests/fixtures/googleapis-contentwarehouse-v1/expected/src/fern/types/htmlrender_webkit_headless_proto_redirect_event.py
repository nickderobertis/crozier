

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htmlrender_webkit_headless_proto_redirect_event_http_method import (
    HtmlrenderWebkitHeadlessProtoRedirectEventHttpMethod,
)
from .htmlrender_webkit_headless_proto_redirect_event_refresh_type import (
    HtmlrenderWebkitHeadlessProtoRedirectEventRefreshType,
)
from .htmlrender_webkit_headless_proto_redirect_event_type import HtmlrenderWebkitHeadlessProtoRedirectEventType


class HtmlrenderWebkitHeadlessProtoRedirectEvent(UniversalBaseModel):
    """
    A redirect event represents a change in the resource URL for a document. This includes HTTP redirects, as well things which trigger client navigations such as script changing window.location, tags, HTTP Refresh headers, etc.
    """

    http_method: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoRedirectEventHttpMethod],
        FieldMetadata(alias="httpMethod"),
        pydantic.Field(alias="httpMethod", description="The HTTP method of the request for the redirect target."),
    ] = None
    """
    The HTTP method of the request for the redirect target.
    """

    http_status_code: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="httpStatusCode"),
        pydantic.Field(
            alias="httpStatusCode",
            description="For HTTP redirects, the HTTP status code returned in the initial HTTP response.",
        ),
    ] = None
    """
    For HTTP redirects, the HTTP status code returned in the initial HTTP response.
    """

    refresh_type: typing_extensions.Annotated[
        typing.Optional[HtmlrenderWebkitHeadlessProtoRedirectEventRefreshType],
        FieldMetadata(alias="refreshType"),
        pydantic.Field(alias="refreshType"),
    ] = None
    target_content_downloaded: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="targetContentDownloaded"),
        pydantic.Field(
            alias="targetContentDownloaded",
            description="True if the redirect led to a download instead of loading a new page. Note that such redirects can appear anywhere in the list of redirect events.",
        ),
    ] = None
    """
    True if the redirect led to a download instead of loading a new page. Note that such redirects can appear anywhere in the list of redirect events.
    """

    target_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="targetUrl"), pydantic.Field(alias="targetUrl")
    ] = None
    type: typing.Optional[HtmlrenderWebkitHeadlessProtoRedirectEventType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
