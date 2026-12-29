

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_ai_platform_tenantresource_service_account_identity import (
    CloudAiPlatformTenantresourceServiceAccountIdentity,
)
from .cloud_ai_platform_tenantresource_tenant_project_resource import CloudAiPlatformTenantresourceTenantProjectResource


class CloudAiPlatformTenantresourceTenantResource(UniversalBaseModel):
    """
    A collection of tenant resources.
    """

    p4service_accounts: typing_extensions.Annotated[
        typing.Optional[typing.List[CloudAiPlatformTenantresourceServiceAccountIdentity]],
        FieldMetadata(alias="p4ServiceAccounts"),
        pydantic.Field(
            alias="p4ServiceAccounts",
            description="A list of P4 service accounts (go/p4sa) to provision or deprovision.",
        ),
    ] = None
    """
    A list of P4 service accounts (go/p4sa) to provision or deprovision.
    """

    tenant_project_resources: typing_extensions.Annotated[
        typing.Optional[typing.List[CloudAiPlatformTenantresourceTenantProjectResource]],
        FieldMetadata(alias="tenantProjectResources"),
        pydantic.Field(
            alias="tenantProjectResources",
            description="A list of tenant projects and tenant resources to provision or deprovision.",
        ),
    ] = None
    """
    A list of tenant projects and tenant resources to provision or deprovision.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
