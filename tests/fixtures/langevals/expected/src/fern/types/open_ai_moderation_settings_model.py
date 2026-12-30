

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OpenAiModerationSettingsModel(enum.StrEnum):
    """
    The model version to use, `text-moderation-latest` will be automatically upgraded over time, while `text-moderation-stable` will only be updated with advanced notice by OpenAI.
    """

    TEXT_MODERATION_STABLE = "text-moderation-stable"
    TEXT_MODERATION_LATEST = "text-moderation-latest"

    def visit(
        self,
        text_moderation_stable: typing.Callable[[], T_Result],
        text_moderation_latest: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OpenAiModerationSettingsModel.TEXT_MODERATION_STABLE:
            return text_moderation_stable()
        if self is OpenAiModerationSettingsModel.TEXT_MODERATION_LATEST:
            return text_moderation_latest()
