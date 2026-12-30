

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_ai_platform_tenantresource_cloud_sql_instance_config import (
    CloudAiPlatformTenantresourceCloudSqlInstanceConfig,
)
from .cloud_ai_platform_tenantresource_gcs_bucket_config import CloudAiPlatformTenantresourceGcsBucketConfig
from .cloud_ai_platform_tenantresource_iam_policy_binding import CloudAiPlatformTenantresourceIamPolicyBinding
from .cloud_ai_platform_tenantresource_infra_spanner_config import CloudAiPlatformTenantresourceInfraSpannerConfig
from .cloud_ai_platform_tenantresource_tenant_project_config import CloudAiPlatformTenantresourceTenantProjectConfig
from .cloud_ai_platform_tenantresource_tenant_service_account_identity import (
    CloudAiPlatformTenantresourceTenantServiceAccountIdentity,
)


class CloudAiPlatformTenantresourceTenantProjectResource(UniversalBaseModel):
    """
    The tenant project and tenant resources. Next ID: 10
    """

    cloud_sql_instances: typing_extensions.Annotated[
        typing.Optional[typing.List[CloudAiPlatformTenantresourceCloudSqlInstanceConfig]],
        FieldMetadata(alias="cloudSqlInstances"),
        pydantic.Field(
            alias="cloudSqlInstances",
            description="The CloudSQL instances that are provisioned under the tenant project.",
        ),
    ] = None
    """
    The CloudSQL instances that are provisioned under the tenant project.
    """

    gcs_buckets: typing_extensions.Annotated[
        typing.Optional[typing.List[CloudAiPlatformTenantresourceGcsBucketConfig]],
        FieldMetadata(alias="gcsBuckets"),
        pydantic.Field(
            alias="gcsBuckets", description="The GCS buckets that are provisioned under the tenant project."
        ),
    ] = None
    """
    The GCS buckets that are provisioned under the tenant project.
    """

    iam_policy_bindings: typing_extensions.Annotated[
        typing.Optional[typing.List[CloudAiPlatformTenantresourceIamPolicyBinding]],
        FieldMetadata(alias="iamPolicyBindings"),
        pydantic.Field(
            alias="iamPolicyBindings",
            description="The dynamic IAM bindings that are granted under the tenant project. Note: this should only add new bindings to the project if they don't exist and the existing bindings won't be affected.",
        ),
    ] = None
    """
    The dynamic IAM bindings that are granted under the tenant project. Note: this should only add new bindings to the project if they don't exist and the existing bindings won't be affected.
    """

    infra_spanner_configs: typing_extensions.Annotated[
        typing.Optional[typing.List[CloudAiPlatformTenantresourceInfraSpannerConfig]],
        FieldMetadata(alias="infraSpannerConfigs"),
        pydantic.Field(
            alias="infraSpannerConfigs",
            description="The Infra Spanner databases that are provisioned under the tenant project. Note: this is an experimental feature.",
        ),
    ] = None
    """
    The Infra Spanner databases that are provisioned under the tenant project. Note: this is an experimental feature.
    """

    tag: typing.Optional[str] = pydantic.Field(default=None)
    """
    Input/Output [Required]. The tag that uniquely identifies a tenant project within a tenancy unit. Note: for the same tenant project tag, all tenant manager operations should be idempotent.
    """

    tenant_project_config: typing_extensions.Annotated[
        typing.Optional[CloudAiPlatformTenantresourceTenantProjectConfig],
        FieldMetadata(alias="tenantProjectConfig"),
        pydantic.Field(alias="tenantProjectConfig", description="The configurations of a tenant project."),
    ] = None
    """
    The configurations of a tenant project.
    """

    tenant_project_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tenantProjectId"),
        pydantic.Field(
            alias="tenantProjectId", description="Output only. The tenant project ID that has been created."
        ),
    ] = None
    """
    Output only. The tenant project ID that has been created.
    """

    tenant_project_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tenantProjectNumber"),
        pydantic.Field(
            alias="tenantProjectNumber", description="Output only. The tenant project number that has been created."
        ),
    ] = None
    """
    Output only. The tenant project number that has been created.
    """

    tenant_service_accounts: typing_extensions.Annotated[
        typing.Optional[typing.List[CloudAiPlatformTenantresourceTenantServiceAccountIdentity]],
        FieldMetadata(alias="tenantServiceAccounts"),
        pydantic.Field(
            alias="tenantServiceAccounts",
            description="The service account identities (or enabled API service's P4SA) that are expclicitly created under the tenant project (before JIT provisioning during enabled API services).",
        ),
    ] = None
    """
    The service account identities (or enabled API service's P4SA) that are expclicitly created under the tenant project (before JIT provisioning during enabled API services).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
