

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HmacAuthPluginConfigurationHash(enum.StrEnum):
    """
    The hash algorithm used to generate the HMAC signature.
    """

    MD5 = "md5"
    SHA1 = "sha-1"
    SHA256 = "sha-256"
    SHA512 = "sha-512"

    def visit(
        self,
        md5: typing.Callable[[], T_Result],
        sha1: typing.Callable[[], T_Result],
        sha256: typing.Callable[[], T_Result],
        sha512: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HmacAuthPluginConfigurationHash.MD5:
            return md5()
        if self is HmacAuthPluginConfigurationHash.SHA1:
            return sha1()
        if self is HmacAuthPluginConfigurationHash.SHA256:
            return sha256()
        if self is HmacAuthPluginConfigurationHash.SHA512:
            return sha512()
