

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .azure_regions import AzureRegions


class AzureProviderSettings(UniversalBaseModel):
    resource_group_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resourceGroupName"), pydantic.Field(alias="resourceGroupName")
    ] = None
    region: typing.Optional[AzureRegions] = None
    aks_cluster_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="aksClusterName"), pydantic.Field(alias="aksClusterName")
    ] = None
    dns_prefix: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dnsPrefix"), pydantic.Field(alias="dnsPrefix")
    ] = None
    default_node_pool_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="defaultNodePoolName"), pydantic.Field(alias="defaultNodePoolName")
    ] = None
    tags: typing.Optional[typing.Dict[str, str]] = None
    v_net_cidr: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="vNetCidr"), pydantic.Field(alias="vNetCidr")
    ] = None
    v_net_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="vNetName"), pydantic.Field(alias="vNetName")
    ] = None
    storage_account_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storageAccountName"), pydantic.Field(alias="storageAccountName")
    ] = None
    config_container_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="configContainerName"), pydantic.Field(alias="configContainerName")
    ] = None
    import_container_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="importContainerName"), pydantic.Field(alias="importContainerName")
    ] = None
    availability_zones: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="availabilityZones"),
        pydantic.Field(alias="availabilityZones"),
    ] = None
    az_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="azCount"), pydantic.Field(alias="azCount")
    ] = None
    deployment_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deploymentName"), pydantic.Field(alias="deploymentName")
    ] = None
    msi_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="msiName"), pydantic.Field(alias="msiName")
    ] = None
    tenant_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tenantId"), pydantic.Field(alias="tenantId")
    ] = None
    subscription_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="subscriptionId"), pydantic.Field(alias="subscriptionId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
