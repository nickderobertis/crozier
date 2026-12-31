

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode(enum.StrEnum):
    AUTO = "auto"
    OBSERVE = "observe"
    DISABLED = "disabled"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        observe: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode.AUTO:
            return auto()
        if self is PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode.OBSERVE:
            return observe()
        if self is PatchTopologiesByIdDiscoveryPolicyRequestAttachmentsItemPolicyMode.DISABLED:
            return disabled()
