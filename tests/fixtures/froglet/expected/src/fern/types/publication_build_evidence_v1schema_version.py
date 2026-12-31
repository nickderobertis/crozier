

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationBuildEvidenceV1SchemaVersion(enum.StrEnum):
    FROGLET_PUBLICATION_BUILD_EVIDENCE_V1 = "froglet.publication-build-evidence.v1"

    def visit(self, froglet_publication_build_evidence_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationBuildEvidenceV1SchemaVersion.FROGLET_PUBLICATION_BUILD_EVIDENCE_V1:
            return froglet_publication_build_evidence_v1()
