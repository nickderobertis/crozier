

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersNumberTypeSubTypeItem(enum.StrEnum):
    NONE = "NONE"
    ORDINAL = "ORDINAL"
    NUMERIC = "NUMERIC"
    INTEGER = "INTEGER"
    FLOAT = "FLOAT"
    NUMBER_PROTO = "NUMBER_PROTO"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        ordinal: typing.Callable[[], T_Result],
        numeric: typing.Callable[[], T_Result],
        integer: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
        number_proto: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersNumberTypeSubTypeItem.NONE:
            return none()
        if self is KnowledgeAnswersNumberTypeSubTypeItem.ORDINAL:
            return ordinal()
        if self is KnowledgeAnswersNumberTypeSubTypeItem.NUMERIC:
            return numeric()
        if self is KnowledgeAnswersNumberTypeSubTypeItem.INTEGER:
            return integer()
        if self is KnowledgeAnswersNumberTypeSubTypeItem.FLOAT:
            return float_()
        if self is KnowledgeAnswersNumberTypeSubTypeItem.NUMBER_PROTO:
            return number_proto()
