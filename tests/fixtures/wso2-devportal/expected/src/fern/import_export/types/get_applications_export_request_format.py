

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApplicationsExportRequestFormat(enum.StrEnum):
    JSON = "JSON"
    YAML = "YAML"

    def visit(self, json: typing.Callable[[], T_Result], yaml: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApplicationsExportRequestFormat.JSON:
            return json()
        if self is GetApplicationsExportRequestFormat.YAML:
            return yaml()
