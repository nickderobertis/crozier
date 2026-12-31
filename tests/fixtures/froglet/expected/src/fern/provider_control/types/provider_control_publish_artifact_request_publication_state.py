

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderControlPublishArtifactRequestPublicationState(enum.StrEnum):
    ACTIVE = "active"
    HIDDEN = "hidden"

    def visit(self, active: typing.Callable[[], T_Result], hidden: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderControlPublishArtifactRequestPublicationState.ACTIVE:
            return active()
        if self is ProviderControlPublishArtifactRequestPublicationState.HIDDEN:
            return hidden()
