

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerTrawlerPrivateFetchReplyDataCdnProvider(enum.StrEnum):
    NON_CDN = "NON_CDN"
    CLOUDFLARE = "CLOUDFLARE"

    def visit(self, non_cdn: typing.Callable[[], T_Result], cloudflare: typing.Callable[[], T_Result]) -> T_Result:
        if self is TrawlerTrawlerPrivateFetchReplyDataCdnProvider.NON_CDN:
            return non_cdn()
        if self is TrawlerTrawlerPrivateFetchReplyDataCdnProvider.CLOUDFLARE:
            return cloudflare()
