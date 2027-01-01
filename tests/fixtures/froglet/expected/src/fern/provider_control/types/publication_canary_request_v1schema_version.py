

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationCanaryRequestV1SchemaVersion(enum.StrEnum):
    FROGLET_PUBLICATION_CANARY_REQUEST_V1 = "froglet.publication-canary-request.v1"

    def visit(self, froglet_publication_canary_request_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationCanaryRequestV1SchemaVersion.FROGLET_PUBLICATION_CANARY_REQUEST_V1:
            return froglet_publication_canary_request_v1()
