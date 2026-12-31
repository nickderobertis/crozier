

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaInitialInfoDefaultSignatureAlgorithm(enum.StrEnum):
    """
    Signature algorithm to use when signing certificates.
    """

    SHA256WITH_RSA = "SHA256WithRSA"
    SHA512WITH_RSA = "SHA512WithRSA"

    def visit(
        self, sha256with_rsa: typing.Callable[[], T_Result], sha512with_rsa: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CaInitialInfoDefaultSignatureAlgorithm.SHA256WITH_RSA:
            return sha256with_rsa()
        if self is CaInitialInfoDefaultSignatureAlgorithm.SHA512WITH_RSA:
            return sha512with_rsa()
