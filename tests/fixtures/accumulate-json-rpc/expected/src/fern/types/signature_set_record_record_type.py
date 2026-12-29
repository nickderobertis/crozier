

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignatureSetRecordRecordType(enum.StrEnum):
    SIGNATURE_SET = "signatureSet"

    def visit(self, signature_set: typing.Callable[[], T_Result]) -> T_Result:
        if self is SignatureSetRecordRecordType.SIGNATURE_SET:
            return signature_set()
