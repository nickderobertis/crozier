

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetFeaturesRequestFilterLang(enum.StrEnum):
    CQL_TEXT = "cql-text"
    CQL_JSON = "cql-json"

    def visit(self, cql_text: typing.Callable[[], T_Result], cql_json: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetFeaturesRequestFilterLang.CQL_TEXT:
            return cql_text()
        if self is GetFeaturesRequestFilterLang.CQL_JSON:
            return cql_json()
