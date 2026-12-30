

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextRecommendedAction(enum.StrEnum):
    POINTS_RECONCILE = "points_reconcile"
    COLLECTION_REINDEX = "collection_reindex"
    REPAIR_SOURCE = "repair_source"
    REPAIR_PERMISSIONS = "repair_permissions"
    RECREATE_COLLECTION = "recreate_collection"
    CONTACT_SUPPORT = "contact_support"

    def visit(
        self,
        points_reconcile: typing.Callable[[], T_Result],
        collection_reindex: typing.Callable[[], T_Result],
        repair_source: typing.Callable[[], T_Result],
        repair_permissions: typing.Callable[[], T_Result],
        recreate_collection: typing.Callable[[], T_Result],
        contact_support: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextRecommendedAction.POINTS_RECONCILE:
            return points_reconcile()
        if self is ContextRecommendedAction.COLLECTION_REINDEX:
            return collection_reindex()
        if self is ContextRecommendedAction.REPAIR_SOURCE:
            return repair_source()
        if self is ContextRecommendedAction.REPAIR_PERMISSIONS:
            return repair_permissions()
        if self is ContextRecommendedAction.RECREATE_COLLECTION:
            return recreate_collection()
        if self is ContextRecommendedAction.CONTACT_SUPPORT:
            return contact_support()
