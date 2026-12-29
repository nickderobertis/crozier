

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerTrawlerPrivateFetchReplyDataAuthenticationInfo(enum.StrEnum):
    """
    Stores the OAuth authentication method.
    """

    AUTHORIZATION_UNKNOWN = "AUTHORIZATION_UNKNOWN"
    AUTHORIZATION_REQUEST_HEADER = "AUTHORIZATION_REQUEST_HEADER"
    AUTHORIZATION_POST_BODY = "AUTHORIZATION_POST_BODY"
    AUTHORIZATION_QUERY_PARAMETER = "AUTHORIZATION_QUERY_PARAMETER"

    def visit(
        self,
        authorization_unknown: typing.Callable[[], T_Result],
        authorization_request_header: typing.Callable[[], T_Result],
        authorization_post_body: typing.Callable[[], T_Result],
        authorization_query_parameter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerTrawlerPrivateFetchReplyDataAuthenticationInfo.AUTHORIZATION_UNKNOWN:
            return authorization_unknown()
        if self is TrawlerTrawlerPrivateFetchReplyDataAuthenticationInfo.AUTHORIZATION_REQUEST_HEADER:
            return authorization_request_header()
        if self is TrawlerTrawlerPrivateFetchReplyDataAuthenticationInfo.AUTHORIZATION_POST_BODY:
            return authorization_post_body()
        if self is TrawlerTrawlerPrivateFetchReplyDataAuthenticationInfo.AUTHORIZATION_QUERY_PARAMETER:
            return authorization_query_parameter()
