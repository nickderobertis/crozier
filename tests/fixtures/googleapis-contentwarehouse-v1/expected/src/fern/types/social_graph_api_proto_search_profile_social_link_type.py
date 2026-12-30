

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoSearchProfileSocialLinkType(enum.StrEnum):
    SOCIAL_LINK_TYPE_UNKNOWN = "SOCIAL_LINK_TYPE_UNKNOWN"
    FACEBOOK = "FACEBOOK"
    INSTAGRAM = "INSTAGRAM"
    LINKEDIN = "LINKEDIN"
    PINTERIST = "PINTERIST"
    SOUNDCLOUD = "SOUNDCLOUD"
    TWITTER = "TWITTER"
    YOUTUBE = "YOUTUBE"
    PINTEREST = "PINTEREST"
    JUMPROPE = "JUMPROPE"
    TIKTOK = "TIKTOK"
    WORDPRESS = "WORDPRESS"
    FIREWORK = "FIREWORK"
    SNAPCHAT = "SNAPCHAT"

    def visit(
        self,
        social_link_type_unknown: typing.Callable[[], T_Result],
        facebook: typing.Callable[[], T_Result],
        instagram: typing.Callable[[], T_Result],
        linkedin: typing.Callable[[], T_Result],
        pinterist: typing.Callable[[], T_Result],
        soundcloud: typing.Callable[[], T_Result],
        twitter: typing.Callable[[], T_Result],
        youtube: typing.Callable[[], T_Result],
        pinterest: typing.Callable[[], T_Result],
        jumprope: typing.Callable[[], T_Result],
        tiktok: typing.Callable[[], T_Result],
        wordpress: typing.Callable[[], T_Result],
        firework: typing.Callable[[], T_Result],
        snapchat: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.SOCIAL_LINK_TYPE_UNKNOWN:
            return social_link_type_unknown()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.FACEBOOK:
            return facebook()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.INSTAGRAM:
            return instagram()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.LINKEDIN:
            return linkedin()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.PINTERIST:
            return pinterist()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.SOUNDCLOUD:
            return soundcloud()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.TWITTER:
            return twitter()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.YOUTUBE:
            return youtube()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.PINTEREST:
            return pinterest()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.JUMPROPE:
            return jumprope()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.TIKTOK:
            return tiktok()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.WORDPRESS:
            return wordpress()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.FIREWORK:
            return firework()
        if self is SocialGraphApiProtoSearchProfileSocialLinkType.SNAPCHAT:
            return snapchat()
