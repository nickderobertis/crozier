

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NameEnum(enum.StrEnum):
    """
    * `Webhook` - Webhook
    * `Grafana` - Grafana
    """

    WEBHOOK = "Webhook"
    GRAFANA = "Grafana"

    def visit(self, webhook: typing.Callable[[], T_Result], grafana: typing.Callable[[], T_Result]) -> T_Result:
        if self is NameEnum.WEBHOOK:
            return webhook()
        if self is NameEnum.GRAFANA:
            return grafana()
