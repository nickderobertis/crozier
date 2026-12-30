

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerFetchReplyDataHttpProtocol(enum.StrEnum):
    """
    The http protocol we send to fetch this URL. This will only be set if the request is using http
    """

    PROTO_GET = "PROTO_GET"
    PROTO_POST = "PROTO_POST"
    PROTO_HEAD = "PROTO_HEAD"
    PROTO_PUT = "PROTO_PUT"
    PROTO_DELETE = "PROTO_DELETE"
    PROTO_PATCH = "PROTO_PATCH"
    PROTO_OPTIONS = "PROTO_OPTIONS"
    FIRST_PROTO = "FIRST_PROTO"
    NUM_PROTOS = "NUM_PROTOS"

    def visit(
        self,
        proto_get: typing.Callable[[], T_Result],
        proto_post: typing.Callable[[], T_Result],
        proto_head: typing.Callable[[], T_Result],
        proto_put: typing.Callable[[], T_Result],
        proto_delete: typing.Callable[[], T_Result],
        proto_patch: typing.Callable[[], T_Result],
        proto_options: typing.Callable[[], T_Result],
        first_proto: typing.Callable[[], T_Result],
        num_protos: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerFetchReplyDataHttpProtocol.PROTO_GET:
            return proto_get()
        if self is TrawlerFetchReplyDataHttpProtocol.PROTO_POST:
            return proto_post()
        if self is TrawlerFetchReplyDataHttpProtocol.PROTO_HEAD:
            return proto_head()
        if self is TrawlerFetchReplyDataHttpProtocol.PROTO_PUT:
            return proto_put()
        if self is TrawlerFetchReplyDataHttpProtocol.PROTO_DELETE:
            return proto_delete()
        if self is TrawlerFetchReplyDataHttpProtocol.PROTO_PATCH:
            return proto_patch()
        if self is TrawlerFetchReplyDataHttpProtocol.PROTO_OPTIONS:
            return proto_options()
        if self is TrawlerFetchReplyDataHttpProtocol.FIRST_PROTO:
            return first_proto()
        if self is TrawlerFetchReplyDataHttpProtocol.NUM_PROTOS:
            return num_protos()
