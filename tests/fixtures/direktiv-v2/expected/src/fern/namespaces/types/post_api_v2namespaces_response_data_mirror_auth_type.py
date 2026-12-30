

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApiV2NamespacesResponseDataMirrorAuthType(enum.StrEnum):
    """
    this field indicated what kind of authentication is used
    """

    PUBLIC = "public"
    SSH = "ssh"
    TOKEN = "token"

    def visit(
        self,
        public: typing.Callable[[], T_Result],
        ssh: typing.Callable[[], T_Result],
        token: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostApiV2NamespacesResponseDataMirrorAuthType.PUBLIC:
            return public()
        if self is PostApiV2NamespacesResponseDataMirrorAuthType.SSH:
            return ssh()
        if self is PostApiV2NamespacesResponseDataMirrorAuthType.TOKEN:
            return token()
