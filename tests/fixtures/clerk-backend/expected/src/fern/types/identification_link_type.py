

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IdentificationLinkType(enum.StrEnum):
    OAUTH_GOOGLE = "oauth_google"
    OAUTH_MOCK = "oauth_mock"
    SAML = "saml"

    def visit(
        self,
        oauth_google: typing.Callable[[], T_Result],
        oauth_mock: typing.Callable[[], T_Result],
        saml: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IdentificationLinkType.OAUTH_GOOGLE:
            return oauth_google()
        if self is IdentificationLinkType.OAUTH_MOCK:
            return oauth_mock()
        if self is IdentificationLinkType.SAML:
            return saml()
