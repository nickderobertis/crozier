

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DataIntegrityProofType(enum.StrEnum):
    DATA_INTEGRITY_PROOF = "DataIntegrityProof"

    def visit(self, data_integrity_proof: typing.Callable[[], T_Result]) -> T_Result:
        if self is DataIntegrityProofType.DATA_INTEGRITY_PROOF:
            return data_integrity_proof()
