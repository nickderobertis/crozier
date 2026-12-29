

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AsymmetricEncryptedSecretEncryptionAlgorithm(enum.StrEnum):
    """
    The algorithm used to encrypt "Value".
    """

    NONE = "None"
    AES256 = "AES256"
    RSAES_PKCS1V15 = "RSAES_PKCS1_v_1_5"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        aes256: typing.Callable[[], T_Result],
        rsaes_pkcs1v15: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AsymmetricEncryptedSecretEncryptionAlgorithm.NONE:
            return none()
        if self is AsymmetricEncryptedSecretEncryptionAlgorithm.AES256:
            return aes256()
        if self is AsymmetricEncryptedSecretEncryptionAlgorithm.RSAES_PKCS1V15:
            return rsaes_pkcs1v15()
