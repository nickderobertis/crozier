

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1UpdateOptionsUpdateType(enum.StrEnum):
    """
    Type for update.
    """

    UPDATE_TYPE_UNSPECIFIED = "UPDATE_TYPE_UNSPECIFIED"
    UPDATE_TYPE_REPLACE = "UPDATE_TYPE_REPLACE"
    UPDATE_TYPE_MERGE = "UPDATE_TYPE_MERGE"
    UPDATE_TYPE_INSERT_PROPERTIES_BY_NAMES = "UPDATE_TYPE_INSERT_PROPERTIES_BY_NAMES"
    UPDATE_TYPE_REPLACE_PROPERTIES_BY_NAMES = "UPDATE_TYPE_REPLACE_PROPERTIES_BY_NAMES"
    UPDATE_TYPE_DELETE_PROPERTIES_BY_NAMES = "UPDATE_TYPE_DELETE_PROPERTIES_BY_NAMES"
    UPDATE_TYPE_MERGE_AND_REPLACE_OR_INSERT_PROPERTIES_BY_NAMES = (
        "UPDATE_TYPE_MERGE_AND_REPLACE_OR_INSERT_PROPERTIES_BY_NAMES"
    )

    def visit(
        self,
        update_type_unspecified: typing.Callable[[], T_Result],
        update_type_replace: typing.Callable[[], T_Result],
        update_type_merge: typing.Callable[[], T_Result],
        update_type_insert_properties_by_names: typing.Callable[[], T_Result],
        update_type_replace_properties_by_names: typing.Callable[[], T_Result],
        update_type_delete_properties_by_names: typing.Callable[[], T_Result],
        update_type_merge_and_replace_or_insert_properties_by_names: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1UpdateOptionsUpdateType.UPDATE_TYPE_UNSPECIFIED:
            return update_type_unspecified()
        if self is GoogleCloudContentwarehouseV1UpdateOptionsUpdateType.UPDATE_TYPE_REPLACE:
            return update_type_replace()
        if self is GoogleCloudContentwarehouseV1UpdateOptionsUpdateType.UPDATE_TYPE_MERGE:
            return update_type_merge()
        if self is GoogleCloudContentwarehouseV1UpdateOptionsUpdateType.UPDATE_TYPE_INSERT_PROPERTIES_BY_NAMES:
            return update_type_insert_properties_by_names()
        if self is GoogleCloudContentwarehouseV1UpdateOptionsUpdateType.UPDATE_TYPE_REPLACE_PROPERTIES_BY_NAMES:
            return update_type_replace_properties_by_names()
        if self is GoogleCloudContentwarehouseV1UpdateOptionsUpdateType.UPDATE_TYPE_DELETE_PROPERTIES_BY_NAMES:
            return update_type_delete_properties_by_names()
        if (
            self
            is GoogleCloudContentwarehouseV1UpdateOptionsUpdateType.UPDATE_TYPE_MERGE_AND_REPLACE_OR_INSERT_PROPERTIES_BY_NAMES
        ):
            return update_type_merge_and_replace_or_insert_properties_by_names()
