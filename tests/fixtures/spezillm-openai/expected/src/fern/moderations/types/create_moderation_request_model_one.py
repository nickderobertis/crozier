

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateModerationRequestModelOne(enum.StrEnum):
    OMNI_MODERATION_LATEST = "omni-moderation-latest"
    OMNI_MODERATION20240926 = "omni-moderation-2024-09-26"
    TEXT_MODERATION_LATEST = "text-moderation-latest"
    TEXT_MODERATION_STABLE = "text-moderation-stable"

    def visit(
        self,
        omni_moderation_latest: typing.Callable[[], T_Result],
        omni_moderation20240926: typing.Callable[[], T_Result],
        text_moderation_latest: typing.Callable[[], T_Result],
        text_moderation_stable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateModerationRequestModelOne.OMNI_MODERATION_LATEST:
            return omni_moderation_latest()
        if self is CreateModerationRequestModelOne.OMNI_MODERATION20240926:
            return omni_moderation20240926()
        if self is CreateModerationRequestModelOne.TEXT_MODERATION_LATEST:
            return text_moderation_latest()
        if self is CreateModerationRequestModelOne.TEXT_MODERATION_STABLE:
            return text_moderation_stable()
