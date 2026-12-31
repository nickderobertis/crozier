

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationCanaryResultPayloadV1SchemaVersion(enum.StrEnum):
    FROGLET_PUBLICATION_CANARY_RESULT_V1 = "froglet.publication-canary-result.v1"

    def visit(self, froglet_publication_canary_result_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationCanaryResultPayloadV1SchemaVersion.FROGLET_PUBLICATION_CANARY_RESULT_V1:
            return froglet_publication_canary_result_v1()
