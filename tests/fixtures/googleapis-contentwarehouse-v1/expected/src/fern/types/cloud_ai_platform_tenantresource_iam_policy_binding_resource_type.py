

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudAiPlatformTenantresourceIamPolicyBindingResourceType(enum.StrEnum):
    """
    Input/Output [Required]. Specifies the type of resource that will be accessed by members.
    """

    RESOURCE_TYPE_UNSPECIFIED = "RESOURCE_TYPE_UNSPECIFIED"
    PROJECT = "PROJECT"
    SERVICE_ACCOUNT = "SERVICE_ACCOUNT"
    GCS_BUCKET = "GCS_BUCKET"
    SERVICE_CONSUMER = "SERVICE_CONSUMER"
    AR_REPO = "AR_REPO"

    def visit(
        self,
        resource_type_unspecified: typing.Callable[[], T_Result],
        project: typing.Callable[[], T_Result],
        service_account: typing.Callable[[], T_Result],
        gcs_bucket: typing.Callable[[], T_Result],
        service_consumer: typing.Callable[[], T_Result],
        ar_repo: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudAiPlatformTenantresourceIamPolicyBindingResourceType.RESOURCE_TYPE_UNSPECIFIED:
            return resource_type_unspecified()
        if self is CloudAiPlatformTenantresourceIamPolicyBindingResourceType.PROJECT:
            return project()
        if self is CloudAiPlatformTenantresourceIamPolicyBindingResourceType.SERVICE_ACCOUNT:
            return service_account()
        if self is CloudAiPlatformTenantresourceIamPolicyBindingResourceType.GCS_BUCKET:
            return gcs_bucket()
        if self is CloudAiPlatformTenantresourceIamPolicyBindingResourceType.SERVICE_CONSUMER:
            return service_consumer()
        if self is CloudAiPlatformTenantresourceIamPolicyBindingResourceType.AR_REPO:
            return ar_repo()
