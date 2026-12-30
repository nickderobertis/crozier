

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    BABEL = "BABEL"
    YOUTUBE = "YOUTUBE"
    WHOS_DOWN = "WHOS_DOWN"
    YOUTUBE_MANGO = "YOUTUBE_MANGO"
    PHOTOS = "PHOTOS"
    GOOGLE_ASSISTANT = "GOOGLE_ASSISTANT"
    KABOO = "KABOO"
    COMMERCE_PLATFORM = "COMMERCE_PLATFORM"
    SPACES = "SPACES"
    MAPS = "MAPS"
    LOUPE_UNUSED = "LOUPE_UNUSED"
    POMEROY = "POMEROY"
    LOUPE = "LOUPE"
    PEOPLE_PLAYGROUND = "PEOPLE_PLAYGROUND"
    NEWS360 = "NEWS_360"
    DUO = "DUO"
    MEET = "MEET"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        babel: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        whos_down: typing.Callable[[], T_Result],
        youtube_mango: typing.Callable[[], T_Result],
        photos: typing.Callable[[], T_Result],
        google_assistant: typing.Callable[[], T_Result],
        kaboo: typing.Callable[[], T_Result],
        commerce_platform: typing.Callable[[], T_Result],
        spaces: typing.Callable[[], T_Result],
        maps: typing.Callable[[], T_Result],
        loupe_unused: typing.Callable[[], T_Result],
        pomeroy: typing.Callable[[], T_Result],
        loupe: typing.Callable[[], T_Result],
        people_playground: typing.Callable[[], T_Result],
        news360: typing.Callable[[], T_Result],
        duo: typing.Callable[[], T_Result],
        meet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.BABEL:
            return babel()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.YOUTUBE:
            return youtube()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.WHOS_DOWN:
            return whos_down()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.YOUTUBE_MANGO:
            return youtube_mango()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.PHOTOS:
            return photos()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.GOOGLE_ASSISTANT:
            return google_assistant()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.KABOO:
            return kaboo()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.COMMERCE_PLATFORM:
            return commerce_platform()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.SPACES:
            return spaces()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.MAPS:
            return maps()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.LOUPE_UNUSED:
            return loupe_unused()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.POMEROY:
            return pomeroy()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.LOUPE:
            return loupe()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.PEOPLE_PLAYGROUND:
            return people_playground()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.NEWS360:
            return news360()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.DUO:
            return duo()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetAppItem.MEET:
            return meet()
