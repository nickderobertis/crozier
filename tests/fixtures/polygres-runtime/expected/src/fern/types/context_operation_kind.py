

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextOperationKind(enum.StrEnum):
    TEXT_CREATE = "text_create"
    TEXT_UPDATE = "text_update"
    TEXT_DELETE = "text_delete"
    TEXT_REINDEX = "text_reindex"
    COLLECTION_CREATE = "collection_create"
    COLLECTION_SET_DEFAULT = "collection_set_default"
    COLLECTION_UPDATE = "collection_update"
    COLLECTION_DELETE = "collection_delete"
    COLLECTION_REINDEX = "collection_reindex"
    VECTOR_ADD = "vector_add"
    FILTER_ADD_COLUMN = "filter_add_column"
    FILTER_ADD_JSONB_PATH = "filter_add_jsonb_path"
    POINTS_UPSERT = "points_upsert"
    POINTS_DELETE = "points_delete"
    POINTS_RECONCILE = "points_reconcile"

    def visit(
        self,
        text_create: typing.Callable[[], T_Result],
        text_update: typing.Callable[[], T_Result],
        text_delete: typing.Callable[[], T_Result],
        text_reindex: typing.Callable[[], T_Result],
        collection_create: typing.Callable[[], T_Result],
        collection_set_default: typing.Callable[[], T_Result],
        collection_update: typing.Callable[[], T_Result],
        collection_delete: typing.Callable[[], T_Result],
        collection_reindex: typing.Callable[[], T_Result],
        vector_add: typing.Callable[[], T_Result],
        filter_add_column: typing.Callable[[], T_Result],
        filter_add_jsonb_path: typing.Callable[[], T_Result],
        points_upsert: typing.Callable[[], T_Result],
        points_delete: typing.Callable[[], T_Result],
        points_reconcile: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextOperationKind.TEXT_CREATE:
            return text_create()
        if self is ContextOperationKind.TEXT_UPDATE:
            return text_update()
        if self is ContextOperationKind.TEXT_DELETE:
            return text_delete()
        if self is ContextOperationKind.TEXT_REINDEX:
            return text_reindex()
        if self is ContextOperationKind.COLLECTION_CREATE:
            return collection_create()
        if self is ContextOperationKind.COLLECTION_SET_DEFAULT:
            return collection_set_default()
        if self is ContextOperationKind.COLLECTION_UPDATE:
            return collection_update()
        if self is ContextOperationKind.COLLECTION_DELETE:
            return collection_delete()
        if self is ContextOperationKind.COLLECTION_REINDEX:
            return collection_reindex()
        if self is ContextOperationKind.VECTOR_ADD:
            return vector_add()
        if self is ContextOperationKind.FILTER_ADD_COLUMN:
            return filter_add_column()
        if self is ContextOperationKind.FILTER_ADD_JSONB_PATH:
            return filter_add_jsonb_path()
        if self is ContextOperationKind.POINTS_UPSERT:
            return points_upsert()
        if self is ContextOperationKind.POINTS_DELETE:
            return points_delete()
        if self is ContextOperationKind.POINTS_RECONCILE:
            return points_reconcile()
