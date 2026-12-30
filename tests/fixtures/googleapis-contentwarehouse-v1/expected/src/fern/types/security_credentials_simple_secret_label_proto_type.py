

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SecurityCredentialsSimpleSecretLabelProtoType(enum.StrEnum):
    """
    This is optional because required enums cannot be extended.
    """

    INVALID = "INVALID"
    AUTH_KEY = "AUTH_KEY"
    INVITE = "INVITE"
    GENERIC_SECRET = "GENERIC_SECRET"
    CAP_TOKEN = "CAP_TOKEN"
    REKE = "REKE"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        auth_key: typing.Callable[[], T_Result],
        invite: typing.Callable[[], T_Result],
        generic_secret: typing.Callable[[], T_Result],
        cap_token: typing.Callable[[], T_Result],
        reke: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SecurityCredentialsSimpleSecretLabelProtoType.INVALID:
            return invalid()
        if self is SecurityCredentialsSimpleSecretLabelProtoType.AUTH_KEY:
            return auth_key()
        if self is SecurityCredentialsSimpleSecretLabelProtoType.INVITE:
            return invite()
        if self is SecurityCredentialsSimpleSecretLabelProtoType.GENERIC_SECRET:
            return generic_secret()
        if self is SecurityCredentialsSimpleSecretLabelProtoType.CAP_TOKEN:
            return cap_token()
        if self is SecurityCredentialsSimpleSecretLabelProtoType.REKE:
            return reke()
