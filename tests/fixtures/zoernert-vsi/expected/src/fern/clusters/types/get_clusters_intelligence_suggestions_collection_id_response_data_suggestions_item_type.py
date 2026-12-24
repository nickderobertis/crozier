

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType(enum.StrEnum):
    MOVE_TO_EXISTING = "move_to_existing"
    CREATE_NEW = "create_new"

    def visit(
        self, move_to_existing: typing.Callable[[], T_Result], create_new: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType.MOVE_TO_EXISTING:
            return move_to_existing()
        if self is GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType.CREATE_NEW:
            return create_new()
