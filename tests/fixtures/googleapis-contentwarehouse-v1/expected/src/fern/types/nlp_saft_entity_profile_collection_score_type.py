

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftEntityProfileCollectionScoreType(enum.StrEnum):
    COLLECTION_GIVEN_ENTITY = "COLLECTION_GIVEN_ENTITY"
    ENTITY_GIVEN_COLLECTION = "ENTITY_GIVEN_COLLECTION"

    def visit(
        self,
        collection_given_entity: typing.Callable[[], T_Result],
        entity_given_collection: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftEntityProfileCollectionScoreType.COLLECTION_GIVEN_ENTITY:
            return collection_given_entity()
        if self is NlpSaftEntityProfileCollectionScoreType.ENTITY_GIVEN_COLLECTION:
            return entity_given_collection()
