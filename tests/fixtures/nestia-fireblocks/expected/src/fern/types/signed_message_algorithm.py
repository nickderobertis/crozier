

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignedMessageAlgorithm(enum.StrEnum):
    MPC_ECDSA_SECP256K1 = "MPC_ECDSA_SECP256K1"
    MPC_EDDSA_ED25519 = "MPC_EDDSA_ED25519"

    def visit(
        self, mpc_ecdsa_secp256k1: typing.Callable[[], T_Result], mpc_eddsa_ed25519: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SignedMessageAlgorithm.MPC_ECDSA_SECP256K1:
            return mpc_ecdsa_secp256k1()
        if self is SignedMessageAlgorithm.MPC_EDDSA_ED25519:
            return mpc_eddsa_ed25519()
