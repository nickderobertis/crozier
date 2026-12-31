

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderControlPublishArtifactRequestSchemaVersion(enum.StrEnum):
    """
    Required for current authoring adapters; legacy direct clients may omit it.
    """

    FROGLET_PUBLICATION_INTENT_V1 = "froglet.publication-intent.v1"

    def visit(self, froglet_publication_intent_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderControlPublishArtifactRequestSchemaVersion.FROGLET_PUBLICATION_INTENT_V1:
            return froglet_publication_intent_v1()
