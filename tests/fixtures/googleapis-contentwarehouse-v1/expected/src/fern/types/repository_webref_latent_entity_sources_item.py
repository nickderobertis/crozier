

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefLatentEntitySourcesItem(enum.StrEnum):
    INVALID = "INVALID"
    VERTICAL_SPECIFIC_RELATIONS = "VERTICAL_SPECIFIC_RELATIONS"
    NN_HIERARCHY_V1 = "NN_HIERARCHY_V1"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        vertical_specific_relations: typing.Callable[[], T_Result],
        nn_hierarchy_v1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefLatentEntitySourcesItem.INVALID:
            return invalid()
        if self is RepositoryWebrefLatentEntitySourcesItem.VERTICAL_SPECIFIC_RELATIONS:
            return vertical_specific_relations()
        if self is RepositoryWebrefLatentEntitySourcesItem.NN_HIERARCHY_V1:
            return nn_hierarchy_v1()
