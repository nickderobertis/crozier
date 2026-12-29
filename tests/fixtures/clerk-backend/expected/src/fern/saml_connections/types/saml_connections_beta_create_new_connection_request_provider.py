

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SamlConnectionsBetaCreateNewConnectionRequestProvider(enum.StrEnum):
    """
    The IdP provider of the connection.
    """

    SAML_CUSTOM = "saml_custom"
    SAML_OKTA = "saml_okta"
    SAML_GOOGLE = "saml_google"
    SAML_MICROSOFT = "saml_microsoft"

    def visit(
        self,
        saml_custom: typing.Callable[[], T_Result],
        saml_okta: typing.Callable[[], T_Result],
        saml_google: typing.Callable[[], T_Result],
        saml_microsoft: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SamlConnectionsBetaCreateNewConnectionRequestProvider.SAML_CUSTOM:
            return saml_custom()
        if self is SamlConnectionsBetaCreateNewConnectionRequestProvider.SAML_OKTA:
            return saml_okta()
        if self is SamlConnectionsBetaCreateNewConnectionRequestProvider.SAML_GOOGLE:
            return saml_google()
        if self is SamlConnectionsBetaCreateNewConnectionRequestProvider.SAML_MICROSOFT:
            return saml_microsoft()
