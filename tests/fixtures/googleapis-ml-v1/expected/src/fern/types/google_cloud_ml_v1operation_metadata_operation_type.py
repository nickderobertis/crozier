

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudMlV1OperationMetadataOperationType(enum.StrEnum):
    """
    The operation type.
    """

    OPERATION_TYPE_UNSPECIFIED = "OPERATION_TYPE_UNSPECIFIED"
    CREATE_VERSION = "CREATE_VERSION"
    DELETE_VERSION = "DELETE_VERSION"
    DELETE_MODEL = "DELETE_MODEL"
    UPDATE_MODEL = "UPDATE_MODEL"
    UPDATE_VERSION = "UPDATE_VERSION"
    UPDATE_CONFIG = "UPDATE_CONFIG"

    def visit(
        self,
        operation_type_unspecified: typing.Callable[[], T_Result],
        create_version: typing.Callable[[], T_Result],
        delete_version: typing.Callable[[], T_Result],
        delete_model: typing.Callable[[], T_Result],
        update_model: typing.Callable[[], T_Result],
        update_version: typing.Callable[[], T_Result],
        update_config: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudMlV1OperationMetadataOperationType.OPERATION_TYPE_UNSPECIFIED:
            return operation_type_unspecified()
        if self is GoogleCloudMlV1OperationMetadataOperationType.CREATE_VERSION:
            return create_version()
        if self is GoogleCloudMlV1OperationMetadataOperationType.DELETE_VERSION:
            return delete_version()
        if self is GoogleCloudMlV1OperationMetadataOperationType.DELETE_MODEL:
            return delete_model()
        if self is GoogleCloudMlV1OperationMetadataOperationType.UPDATE_MODEL:
            return update_model()
        if self is GoogleCloudMlV1OperationMetadataOperationType.UPDATE_VERSION:
            return update_version()
        if self is GoogleCloudMlV1OperationMetadataOperationType.UPDATE_CONFIG:
            return update_config()
