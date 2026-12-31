

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationRevisionPayloadV1SchemaVersion(enum.StrEnum):
    FROGLET_PUBLICATION_REVISION_V1 = "froglet.publication-revision.v1"

    def visit(self, froglet_publication_revision_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationRevisionPayloadV1SchemaVersion.FROGLET_PUBLICATION_REVISION_V1:
            return froglet_publication_revision_v1()
