

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp(enum.StrEnum):
    """
    The app to which this client data applies.
    """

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
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.BABEL:
            return babel()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.YOUTUBE:
            return youtube()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.WHOS_DOWN:
            return whos_down()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.YOUTUBE_MANGO:
            return youtube_mango()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.PHOTOS:
            return photos()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.GOOGLE_ASSISTANT:
            return google_assistant()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.KABOO:
            return kaboo()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.COMMERCE_PLATFORM:
            return commerce_platform()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.SPACES:
            return spaces()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.MAPS:
            return maps()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.LOUPE_UNUSED:
            return loupe_unused()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.POMEROY:
            return pomeroy()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.LOUPE:
            return loupe()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.PEOPLE_PLAYGROUND:
            return people_playground()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.NEWS360:
            return news360()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.DUO:
            return duo()
        if self is AppsPeopleOzExternalMergedpeopleapiInAppNotificationTargetClientDataApp.MEET:
            return meet()
