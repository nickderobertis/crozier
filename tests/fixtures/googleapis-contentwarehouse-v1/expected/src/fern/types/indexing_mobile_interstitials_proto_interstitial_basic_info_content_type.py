

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    GENERIC = "GENERIC"
    APP_INSTALL_PROMO = "APP_INSTALL_PROMO"
    COOKIE = "COOKIE"
    ADULT_CONTENT = "ADULT_CONTENT"
    LOGIN = "LOGIN"
    HEALTH_CARE_PROFESSIONAL = "HEALTH_CARE_PROFESSIONAL"
    WHITELISTED = "WHITELISTED"
    ADS = "ADS"
    SUBSCRIPTION = "SUBSCRIPTION"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        generic: typing.Callable[[], T_Result],
        app_install_promo: typing.Callable[[], T_Result],
        cookie: typing.Callable[[], T_Result],
        adult_content: typing.Callable[[], T_Result],
        login: typing.Callable[[], T_Result],
        health_care_professional: typing.Callable[[], T_Result],
        whitelisted: typing.Callable[[], T_Result],
        ads: typing.Callable[[], T_Result],
        subscription: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.UNSPECIFIED:
            return unspecified()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.GENERIC:
            return generic()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.APP_INSTALL_PROMO:
            return app_install_promo()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.COOKIE:
            return cookie()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.ADULT_CONTENT:
            return adult_content()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.LOGIN:
            return login()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.HEALTH_CARE_PROFESSIONAL:
            return health_care_professional()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.WHITELISTED:
            return whitelisted()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.ADS:
            return ads()
        if self is IndexingMobileInterstitialsProtoInterstitialBasicInfoContentType.SUBSCRIPTION:
            return subscription()
