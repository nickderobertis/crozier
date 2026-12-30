

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1AccessControlActionOperationType(enum.StrEnum):
    """
    Identifies the type of operation.
    """

    UNKNOWN = "UNKNOWN"
    ADD_POLICY_BINDING = "ADD_POLICY_BINDING"
    REMOVE_POLICY_BINDING = "REMOVE_POLICY_BINDING"
    REPLACE_POLICY_BINDING = "REPLACE_POLICY_BINDING"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        add_policy_binding: typing.Callable[[], T_Result],
        remove_policy_binding: typing.Callable[[], T_Result],
        replace_policy_binding: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1AccessControlActionOperationType.UNKNOWN:
            return unknown()
        if self is GoogleCloudContentwarehouseV1AccessControlActionOperationType.ADD_POLICY_BINDING:
            return add_policy_binding()
        if self is GoogleCloudContentwarehouseV1AccessControlActionOperationType.REMOVE_POLICY_BINDING:
            return remove_policy_binding()
        if self is GoogleCloudContentwarehouseV1AccessControlActionOperationType.REPLACE_POLICY_BINDING:
            return replace_policy_binding()
