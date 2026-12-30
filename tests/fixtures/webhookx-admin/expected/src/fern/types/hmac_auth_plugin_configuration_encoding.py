

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HmacAuthPluginConfigurationEncoding(enum.StrEnum):
    """
    The encoding format of the generated signature.
    """

    HEX = "hex"
    BASE64 = "base64"
    BASE64URL = "base64url"

    def visit(
        self,
        hex: typing.Callable[[], T_Result],
        base64: typing.Callable[[], T_Result],
        base64url: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HmacAuthPluginConfigurationEncoding.HEX:
            return hex()
        if self is HmacAuthPluginConfigurationEncoding.BASE64:
            return base64()
        if self is HmacAuthPluginConfigurationEncoding.BASE64URL:
            return base64url()
