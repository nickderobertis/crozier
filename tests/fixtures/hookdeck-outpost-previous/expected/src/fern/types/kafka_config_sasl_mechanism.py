

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KafkaConfigSaslMechanism(enum.StrEnum):
    """
    SASL authentication mechanism.
    """

    PLAIN = "plain"
    SCRAM_SHA256 = "scram-sha-256"
    SCRAM_SHA512 = "scram-sha-512"

    def visit(
        self,
        plain: typing.Callable[[], T_Result],
        scram_sha256: typing.Callable[[], T_Result],
        scram_sha512: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KafkaConfigSaslMechanism.PLAIN:
            return plain()
        if self is KafkaConfigSaslMechanism.SCRAM_SHA256:
            return scram_sha256()
        if self is KafkaConfigSaslMechanism.SCRAM_SHA512:
            return scram_sha512()
