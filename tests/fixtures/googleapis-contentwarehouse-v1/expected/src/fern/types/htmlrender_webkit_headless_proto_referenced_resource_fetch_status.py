

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus(enum.StrEnum):
    """
    The FetchStatus returned by the fetcher. Values are taken from wireless_transcoder_fetch.FetchConstants.FetchStatus in fetch_service.proto. The default value is SUCCESS(0).
    """

    SUCCESS = "SUCCESS"
    TIMEOUT = "TIMEOUT"
    CONNECTION_ERROR = "CONNECTION_ERROR"
    IO_ERROR = "IO_ERROR"
    RPC_ERROR = "RPC_ERROR"
    INTERRUPTED = "INTERRUPTED"
    UNSUPPORTED_PROTOCOL = "UNSUPPORTED_PROTOCOL"
    MALFORMED_URL = "MALFORMED_URL"
    TOO_MANY_REDIRECTS = "TOO_MANY_REDIRECTS"
    MALFORMED_RESPONSE = "MALFORMED_RESPONSE"
    NOT_PERMITTED = "NOT_PERMITTED"
    CERTIFICATE_ERROR = "CERTIFICATE_ERROR"
    INVALID_REQUEST = "INVALID_REQUEST"
    BUSY = "BUSY"
    INVALID_CUSTOM_PARAMS = "INVALID_CUSTOM_PARAMS"
    NOT_HANDLED = "NOT_HANDLED"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        timeout: typing.Callable[[], T_Result],
        connection_error: typing.Callable[[], T_Result],
        io_error: typing.Callable[[], T_Result],
        rpc_error: typing.Callable[[], T_Result],
        interrupted: typing.Callable[[], T_Result],
        unsupported_protocol: typing.Callable[[], T_Result],
        malformed_url: typing.Callable[[], T_Result],
        too_many_redirects: typing.Callable[[], T_Result],
        malformed_response: typing.Callable[[], T_Result],
        not_permitted: typing.Callable[[], T_Result],
        certificate_error: typing.Callable[[], T_Result],
        invalid_request: typing.Callable[[], T_Result],
        busy: typing.Callable[[], T_Result],
        invalid_custom_params: typing.Callable[[], T_Result],
        not_handled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.SUCCESS:
            return success()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.TIMEOUT:
            return timeout()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.CONNECTION_ERROR:
            return connection_error()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.IO_ERROR:
            return io_error()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.RPC_ERROR:
            return rpc_error()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.INTERRUPTED:
            return interrupted()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.UNSUPPORTED_PROTOCOL:
            return unsupported_protocol()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.MALFORMED_URL:
            return malformed_url()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.TOO_MANY_REDIRECTS:
            return too_many_redirects()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.MALFORMED_RESPONSE:
            return malformed_response()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.NOT_PERMITTED:
            return not_permitted()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.CERTIFICATE_ERROR:
            return certificate_error()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.INVALID_REQUEST:
            return invalid_request()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.BUSY:
            return busy()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.INVALID_CUSTOM_PARAMS:
            return invalid_custom_params()
        if self is HtmlrenderWebkitHeadlessProtoReferencedResourceFetchStatus.NOT_HANDLED:
            return not_handled()
