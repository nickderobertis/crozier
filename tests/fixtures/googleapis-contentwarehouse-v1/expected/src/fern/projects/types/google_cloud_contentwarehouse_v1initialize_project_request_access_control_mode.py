

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode(enum.StrEnum):
    """
    Required. The access control mode for accessing the customer data
    """

    ACL_MODE_UNKNOWN = "ACL_MODE_UNKNOWN"
    ACL_MODE_UNIVERSAL_ACCESS = "ACL_MODE_UNIVERSAL_ACCESS"
    ACL_MODE_DOCUMENT_LEVEL_ACCESS_CONTROL_BYOID = "ACL_MODE_DOCUMENT_LEVEL_ACCESS_CONTROL_BYOID"
    ACL_MODE_DOCUMENT_LEVEL_ACCESS_CONTROL_GCI = "ACL_MODE_DOCUMENT_LEVEL_ACCESS_CONTROL_GCI"

    def visit(
        self,
        acl_mode_unknown: typing.Callable[[], T_Result],
        acl_mode_universal_access: typing.Callable[[], T_Result],
        acl_mode_document_level_access_control_byoid: typing.Callable[[], T_Result],
        acl_mode_document_level_access_control_gci: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode.ACL_MODE_UNKNOWN:
            return acl_mode_unknown()
        if self is GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode.ACL_MODE_UNIVERSAL_ACCESS:
            return acl_mode_universal_access()
        if (
            self
            is GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode.ACL_MODE_DOCUMENT_LEVEL_ACCESS_CONTROL_BYOID
        ):
            return acl_mode_document_level_access_control_byoid()
        if (
            self
            is GoogleCloudContentwarehouseV1InitializeProjectRequestAccessControlMode.ACL_MODE_DOCUMENT_LEVEL_ACCESS_CONTROL_GCI
        ):
            return acl_mode_document_level_access_control_gci()
