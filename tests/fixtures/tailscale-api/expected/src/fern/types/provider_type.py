

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderType(enum.StrEnum):
    """
    The provider type for the webhook destination, or an empty string if none are applicable.
    Outgoing webhook events are sent in the format expected by the provider type if non-empty.
    """

    SLACK = "slack"
    MATTERMOST = "mattermost"
    GOOGLECHAT = "googlechat"
    DISCORD = "discord"

    def visit(
        self,
        slack: typing.Callable[[], T_Result],
        mattermost: typing.Callable[[], T_Result],
        googlechat: typing.Callable[[], T_Result],
        discord: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProviderType.SLACK:
            return slack()
        if self is ProviderType.MATTERMOST:
            return mattermost()
        if self is ProviderType.GOOGLECHAT:
            return googlechat()
        if self is ProviderType.DISCORD:
            return discord()
