

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateTopologySourceSyncMode(enum.StrEnum):
    MANUAL = "manual"
    ON_VIEW = "on_view"
    WEBHOOK = "webhook"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        on_view: typing.Callable[[], T_Result],
        webhook: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateTopologySourceSyncMode.MANUAL:
            return manual()
        if self is UpdateTopologySourceSyncMode.ON_VIEW:
            return on_view()
        if self is UpdateTopologySourceSyncMode.WEBHOOK:
            return webhook()
