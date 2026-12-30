

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType(enum.StrEnum):
    """
    The device type, which maps into the useragent to be set when initiating the fetch-request, e.g. desktop-googlebot vs. smartphone-googlebot.
    """

    DESKTOP = "DESKTOP"
    SMARTPHONE = "SMARTPHONE"
    MOBILE = "MOBILE"
    JPMOBILE = "JPMOBILE"
    IMAGE = "IMAGE"
    VIDEO = "VIDEO"
    APP = "APP"
    ANDROID_APP = "ANDROID_APP"
    IOS_APP = "IOS_APP"
    PIDGIN = "PIDGIN"

    def visit(
        self,
        desktop: typing.Callable[[], T_Result],
        smartphone: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        jpmobile: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        app: typing.Callable[[], T_Result],
        android_app: typing.Callable[[], T_Result],
        ios_app: typing.Callable[[], T_Result],
        pidgin: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.DESKTOP:
            return desktop()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.SMARTPHONE:
            return smartphone()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.MOBILE:
            return mobile()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.JPMOBILE:
            return jpmobile()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.IMAGE:
            return image()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.VIDEO:
            return video()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.APP:
            return app()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.ANDROID_APP:
            return android_app()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.IOS_APP:
            return ios_app()
        if self is LogsProtoIndexingCrawlerIdCrawlerIdProtoDeviceType.PIDGIN:
            return pidgin()
