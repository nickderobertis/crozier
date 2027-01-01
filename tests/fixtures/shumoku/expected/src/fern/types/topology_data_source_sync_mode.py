

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TopologyDataSourceSyncMode(enum.StrEnum):
    MANUAL = "manual"
    ON_VIEW = "on_view"
    WEBHOOK = "webhook"

    def visit(
        self,
        manual: typing.Callable[[], T_Result],
        on_view: typing.Callable[[], T_Result],
        webhook: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TopologyDataSourceSyncMode.MANUAL:
            return manual()
        if self is TopologyDataSourceSyncMode.ON_VIEW:
            return on_view()
        if self is TopologyDataSourceSyncMode.WEBHOOK:
            return webhook()
