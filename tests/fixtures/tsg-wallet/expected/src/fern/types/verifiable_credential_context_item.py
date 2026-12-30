

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VerifiableCredentialContextItem(enum.StrEnum):
    HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2 = "https://www.w3.org/ns/credentials/v2"
    STRING = "string"

    def visit(
        self, https_www_w3org_ns_credentials_v2: typing.Callable[[], T_Result], string: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is VerifiableCredentialContextItem.HTTPS_WWW_W3ORG_NS_CREDENTIALS_V2:
            return https_www_w3org_ns_credentials_v2()
        if self is VerifiableCredentialContextItem.STRING:
            return string()
