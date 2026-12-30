

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompositeDocIndexingInfoFreshdocsCorporaItem(enum.StrEnum):
    WEB = "WEB"
    REALTIME = "REALTIME"
    CSE = "CSE"
    CSE_PREMIUM = "CSE_PREMIUM"
    BUSTER_IMAGES = "BUSTER_IMAGES"
    NEWS = "NEWS"
    VIDEO = "VIDEO"
    YOUTUBE = "YOUTUBE"
    WEB_INSTANT = "WEB_INSTANT"
    WEB_DAILY = "WEB_DAILY"
    CACHE_COLON = "CACHE_COLON"

    def visit(
        self,
        web: typing.Callable[[], T_Result],
        realtime: typing.Callable[[], T_Result],
        cse: typing.Callable[[], T_Result],
        cse_premium: typing.Callable[[], T_Result],
        buster_images: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        web_instant: typing.Callable[[], T_Result],
        web_daily: typing.Callable[[], T_Result],
        cache_colon: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.WEB:
            return web()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.REALTIME:
            return realtime()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.CSE:
            return cse()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.CSE_PREMIUM:
            return cse_premium()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.BUSTER_IMAGES:
            return buster_images()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.NEWS:
            return news()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.VIDEO:
            return video()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.YOUTUBE:
            return youtube()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.WEB_INSTANT:
            return web_instant()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.WEB_DAILY:
            return web_daily()
        if self is CompositeDocIndexingInfoFreshdocsCorporaItem.CACHE_COLON:
            return cache_colon()
