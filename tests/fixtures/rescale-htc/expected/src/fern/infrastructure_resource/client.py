

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.aws_account_permissions import AwsAccountPermissions
from ..types.cloud_account_provisioning_response import CloudAccountProvisioningResponse
from ..types.cloud_provider import CloudProvider
from ..types.core_type_request import CoreTypeRequest
from ..types.core_type_request1 import CoreTypeRequest1
from ..types.htc_cloud_account import HtcCloudAccount
from ..types.htc_cloud_account_network_configuration import HtcCloudAccountNetworkConfiguration
from ..types.htc_region_configuration import HtcRegionConfiguration
from ..types.htc_rescale_workspace import HtcRescaleWorkspace
from ..types.region_provisioning_response import RegionProvisioningResponse
from ..types.rescale_region import RescaleRegion
from ..types.sce_configuration import SceConfiguration
from ..types.status1 import Status1
from .raw_client import AsyncRawInfrastructureResourceClient, RawInfrastructureResourceClient


OMIT = typing.cast(typing.Any, ...)


class InfrastructureResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInfrastructureResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInfrastructureResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInfrastructureResourceClient
        """
        return self._raw_client

    def get_all_cloud_accounts_in_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcCloudAccount]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcCloudAccount]
            Retrieves all registered cloud accounts in an organization

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.get_all_cloud_accounts_in_organization()
        """
        _response = self._raw_client.get_all_cloud_accounts_in_organization(request_options=request_options)
        return _response.data

    def register_cloud_account(
        self,
        *,
        cloud_account_id: str,
        csp: str,
        rescale_roles: AwsAccountPermissions,
        organization_code: typing.Optional[str] = None,
        htc_cloud_account_organization_code: typing.Optional[str] = OMIT,
        network: typing.Optional[HtcCloudAccountNetworkConfiguration] = OMIT,
        sce: typing.Optional[SceConfiguration] = OMIT,
        workspace_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcCloudAccount:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account Id or GCP project name

        csp : str

        rescale_roles : AwsAccountPermissions

        organization_code : typing.Optional[str]

        htc_cloud_account_organization_code : typing.Optional[str]

        network : typing.Optional[HtcCloudAccountNetworkConfiguration]

        sce : typing.Optional[SceConfiguration]

        workspace_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcCloudAccount
            Successfully registered external cloud account.

        Examples
        --------
        from fern import AwsAccountPermissions, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.register_cloud_account(
            cloud_account_id="1832905767",
            csp="AWS",
            rescale_roles=AwsAccountPermissions(
                cloud_watch_agent_role="cloudWatchAgentRole",
                ebs_csi_controller_role="ebsCsiControllerRole",
                karpenter_controller_role="karpenterControllerRole",
                rescale_eks_cluster_role="rescaleEksClusterRole",
                rescale_eks_node_role="rescaleEksNodeRole",
                rescale_infrastructure_manager_role="rescaleInfrastructureManagerRole",
                rescale_api_role="rescaleApiRole",
                rescale_service_role="rescaleServiceRole",
                vpc_cni_role="vpcCniRole",
            ),
        )
        """
        _response = self._raw_client.register_cloud_account(
            cloud_account_id=cloud_account_id,
            csp=csp,
            rescale_roles=rescale_roles,
            organization_code=organization_code,
            htc_cloud_account_organization_code=htc_cloud_account_organization_code,
            network=network,
            sce=sce,
            workspace_ids=workspace_ids,
            request_options=request_options,
        )
        return _response.data

    def get_external_cloud_account_provisioning_configuration(
        self, *, csp: typing.Optional[CloudProvider] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CloudAccountProvisioningResponse:
        """
        This endpoint returns an S3 URI to an object. This object contains the necessary configuration data, including infrastructure-as-code templates and instructions, for the customer to create and configure identity and access management roles within their cloud account, granting access to Rescale infrastructure provisioning services.

        Parameters
        ----------
        csp : typing.Optional[CloudProvider]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CloudAccountProvisioningResponse
            Successfully retrieved configuration

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.get_external_cloud_account_provisioning_configuration()
        """
        _response = self._raw_client.get_external_cloud_account_provisioning_configuration(
            csp=csp, request_options=request_options
        )
        return _response.data

    def get_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcCloudAccount:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account ID or GCP Project Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcCloudAccount
            Retrieves a registered cloud account

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.get_cloud_account(
            cloud_account_id="cloudAccountId",
        )
        """
        _response = self._raw_client.get_cloud_account(cloud_account_id, request_options=request_options)
        return _response.data

    def get_associated_workspaces_within_a_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcRescaleWorkspace]:
        """
        Parameters
        ----------
        cloud_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcRescaleWorkspace]
            Associated workspaces within a cloud account

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.get_associated_workspaces_within_a_cloud_account(
            cloud_account_id="cloudAccountId",
        )
        """
        _response = self._raw_client.get_associated_workspaces_within_a_cloud_account(
            cloud_account_id, request_options=request_options
        )
        return _response.data

    def associate_a_rescale_workspace_with_cloud_account(
        self,
        cloud_account_id: str,
        *,
        workspace_id: str,
        org_code: str,
        cloud_account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcRescaleWorkspace:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        org_code : str

        cloud_account_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRescaleWorkspace
            Successfully associated Rescale workspace with external cloud account.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.associate_a_rescale_workspace_with_cloud_account(
            cloud_account_id="cloudAccountId",
            workspace_id="04-8473942",
            org_code="rescale",
        )
        """
        _response = self._raw_client.associate_a_rescale_workspace_with_cloud_account(
            cloud_account_id,
            workspace_id=workspace_id,
            org_code=org_code,
            cloud_account_ids=cloud_account_ids,
            request_options=request_options,
        )
        return _response.data

    def get_a_single_associated_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcRescaleWorkspace:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRescaleWorkspace
            Retrieved associated workspace successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.get_a_single_associated_workspace(
            cloud_account_id="cloudAccountId",
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.get_a_single_associated_workspace(
            cloud_account_id, workspace_id, request_options=request_options
        )
        return _response.data

    def gets_configured_regions_for_a_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcRegionConfiguration]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcRegionConfiguration]
            Successfully retrieved regions for a workspace

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.gets_configured_regions_for_a_workspace(
            cloud_account_id="cloudAccountId",
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.gets_configured_regions_for_a_workspace(
            cloud_account_id, workspace_id, request_options=request_options
        )
        return _response.data

    def provision_rsj_infrastructure_for_a_workspace_region(
        self,
        cloud_account_id: str,
        workspace_id: str,
        *,
        region: str,
        core_types: typing.Sequence[CoreTypeRequest1],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegionProvisioningResponse:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : str

        core_types : typing.Sequence[CoreTypeRequest1]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionProvisioningResponse
            Successfully dispatched region provisioning workflow

        Examples
        --------
        from fern import CoreTypeRequest1, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.provision_rsj_infrastructure_for_a_workspace_region(
            cloud_account_id="cloudAccountId",
            workspace_id="workspaceId",
            region="region",
            core_types=[
                CoreTypeRequest1(
                    code="code",
                )
            ],
        )
        """
        _response = self._raw_client.provision_rsj_infrastructure_for_a_workspace_region(
            cloud_account_id, workspace_id, region=region, core_types=core_types, request_options=request_options
        )
        return _response.data

    def gets_a_single_configured_region_for_a_workspace(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcRegionConfiguration:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRegionConfiguration
            Retrieved a region configuration successfully

        Examples
        --------
        from fern import FernApi, RescaleRegion

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.gets_a_single_configured_region_for_a_workspace(
            cloud_account_id="cloudAccountId",
            workspace_id="workspaceId",
            region=RescaleRegion.AWS_AP_SOUTHEAST1,
        )
        """
        _response = self._raw_client.gets_a_single_configured_region_for_a_workspace(
            cloud_account_id, workspace_id, region, request_options=request_options
        )
        return _response.data

    def sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        status: typing.Optional[Status1] = OMIT,
        core_types: typing.Optional[typing.Sequence[CoreTypeRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcRegionConfiguration:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        status : typing.Optional[Status1]

        core_types : typing.Optional[typing.Sequence[CoreTypeRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRegionConfiguration
            Successfully updated the status for a region configuration

        Examples
        --------
        from fern import FernApi, RescaleRegion

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.infrastructure_resource.sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
            cloud_account_id="cloudAccountId",
            workspace_id="workspaceId",
            region=RescaleRegion.AWS_AP_SOUTHEAST1,
        )
        """
        _response = self._raw_client.sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
            cloud_account_id,
            workspace_id,
            region,
            status=status,
            core_types=core_types,
            request_options=request_options,
        )
        return _response.data


class AsyncInfrastructureResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInfrastructureResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInfrastructureResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInfrastructureResourceClient
        """
        return self._raw_client

    async def get_all_cloud_accounts_in_organization(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcCloudAccount]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcCloudAccount]
            Retrieves all registered cloud accounts in an organization

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.get_all_cloud_accounts_in_organization()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_cloud_accounts_in_organization(request_options=request_options)
        return _response.data

    async def register_cloud_account(
        self,
        *,
        cloud_account_id: str,
        csp: str,
        rescale_roles: AwsAccountPermissions,
        organization_code: typing.Optional[str] = None,
        htc_cloud_account_organization_code: typing.Optional[str] = OMIT,
        network: typing.Optional[HtcCloudAccountNetworkConfiguration] = OMIT,
        sce: typing.Optional[SceConfiguration] = OMIT,
        workspace_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcCloudAccount:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account Id or GCP project name

        csp : str

        rescale_roles : AwsAccountPermissions

        organization_code : typing.Optional[str]

        htc_cloud_account_organization_code : typing.Optional[str]

        network : typing.Optional[HtcCloudAccountNetworkConfiguration]

        sce : typing.Optional[SceConfiguration]

        workspace_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcCloudAccount
            Successfully registered external cloud account.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, AwsAccountPermissions

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.register_cloud_account(
                cloud_account_id="1832905767",
                csp="AWS",
                rescale_roles=AwsAccountPermissions(
                    cloud_watch_agent_role="cloudWatchAgentRole",
                    ebs_csi_controller_role="ebsCsiControllerRole",
                    karpenter_controller_role="karpenterControllerRole",
                    rescale_eks_cluster_role="rescaleEksClusterRole",
                    rescale_eks_node_role="rescaleEksNodeRole",
                    rescale_infrastructure_manager_role="rescaleInfrastructureManagerRole",
                    rescale_api_role="rescaleApiRole",
                    rescale_service_role="rescaleServiceRole",
                    vpc_cni_role="vpcCniRole",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_cloud_account(
            cloud_account_id=cloud_account_id,
            csp=csp,
            rescale_roles=rescale_roles,
            organization_code=organization_code,
            htc_cloud_account_organization_code=htc_cloud_account_organization_code,
            network=network,
            sce=sce,
            workspace_ids=workspace_ids,
            request_options=request_options,
        )
        return _response.data

    async def get_external_cloud_account_provisioning_configuration(
        self, *, csp: typing.Optional[CloudProvider] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> CloudAccountProvisioningResponse:
        """
        This endpoint returns an S3 URI to an object. This object contains the necessary configuration data, including infrastructure-as-code templates and instructions, for the customer to create and configure identity and access management roles within their cloud account, granting access to Rescale infrastructure provisioning services.

        Parameters
        ----------
        csp : typing.Optional[CloudProvider]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CloudAccountProvisioningResponse
            Successfully retrieved configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.get_external_cloud_account_provisioning_configuration()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_external_cloud_account_provisioning_configuration(
            csp=csp, request_options=request_options
        )
        return _response.data

    async def get_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcCloudAccount:
        """
        Parameters
        ----------
        cloud_account_id : str
            AWS Account ID or GCP Project Name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcCloudAccount
            Retrieves a registered cloud account

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.get_cloud_account(
                cloud_account_id="cloudAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cloud_account(cloud_account_id, request_options=request_options)
        return _response.data

    async def get_associated_workspaces_within_a_cloud_account(
        self, cloud_account_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcRescaleWorkspace]:
        """
        Parameters
        ----------
        cloud_account_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcRescaleWorkspace]
            Associated workspaces within a cloud account

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.get_associated_workspaces_within_a_cloud_account(
                cloud_account_id="cloudAccountId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_associated_workspaces_within_a_cloud_account(
            cloud_account_id, request_options=request_options
        )
        return _response.data

    async def associate_a_rescale_workspace_with_cloud_account(
        self,
        cloud_account_id: str,
        *,
        workspace_id: str,
        org_code: str,
        cloud_account_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcRescaleWorkspace:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        org_code : str

        cloud_account_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRescaleWorkspace
            Successfully associated Rescale workspace with external cloud account.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.associate_a_rescale_workspace_with_cloud_account(
                cloud_account_id="cloudAccountId",
                workspace_id="04-8473942",
                org_code="rescale",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.associate_a_rescale_workspace_with_cloud_account(
            cloud_account_id,
            workspace_id=workspace_id,
            org_code=org_code,
            cloud_account_ids=cloud_account_ids,
            request_options=request_options,
        )
        return _response.data

    async def get_a_single_associated_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcRescaleWorkspace:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRescaleWorkspace
            Retrieved associated workspace successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.get_a_single_associated_workspace(
                cloud_account_id="cloudAccountId",
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_single_associated_workspace(
            cloud_account_id, workspace_id, request_options=request_options
        )
        return _response.data

    async def gets_configured_regions_for_a_workspace(
        self, cloud_account_id: str, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[HtcRegionConfiguration]:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[HtcRegionConfiguration]
            Successfully retrieved regions for a workspace

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.gets_configured_regions_for_a_workspace(
                cloud_account_id="cloudAccountId",
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gets_configured_regions_for_a_workspace(
            cloud_account_id, workspace_id, request_options=request_options
        )
        return _response.data

    async def provision_rsj_infrastructure_for_a_workspace_region(
        self,
        cloud_account_id: str,
        workspace_id: str,
        *,
        region: str,
        core_types: typing.Sequence[CoreTypeRequest1],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> RegionProvisioningResponse:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : str

        core_types : typing.Sequence[CoreTypeRequest1]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionProvisioningResponse
            Successfully dispatched region provisioning workflow

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CoreTypeRequest1

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.provision_rsj_infrastructure_for_a_workspace_region(
                cloud_account_id="cloudAccountId",
                workspace_id="workspaceId",
                region="region",
                core_types=[
                    CoreTypeRequest1(
                        code="code",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.provision_rsj_infrastructure_for_a_workspace_region(
            cloud_account_id, workspace_id, region=region, core_types=core_types, request_options=request_options
        )
        return _response.data

    async def gets_a_single_configured_region_for_a_workspace(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcRegionConfiguration:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRegionConfiguration
            Retrieved a region configuration successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RescaleRegion

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.gets_a_single_configured_region_for_a_workspace(
                cloud_account_id="cloudAccountId",
                workspace_id="workspaceId",
                region=RescaleRegion.AWS_AP_SOUTHEAST1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.gets_a_single_configured_region_for_a_workspace(
            cloud_account_id, workspace_id, region, request_options=request_options
        )
        return _response.data

    async def sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
        self,
        cloud_account_id: str,
        workspace_id: str,
        region: RescaleRegion,
        *,
        status: typing.Optional[Status1] = OMIT,
        core_types: typing.Optional[typing.Sequence[CoreTypeRequest]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcRegionConfiguration:
        """
        Parameters
        ----------
        cloud_account_id : str

        workspace_id : str

        region : RescaleRegion

        status : typing.Optional[Status1]

        core_types : typing.Optional[typing.Sequence[CoreTypeRequest]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRegionConfiguration
            Successfully updated the status for a region configuration

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, RescaleRegion

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.infrastructure_resource.sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
                cloud_account_id="cloudAccountId",
                workspace_id="workspaceId",
                region=RescaleRegion.AWS_AP_SOUTHEAST1,
            )


        asyncio.run(main())
        """
        _response = (
            await self._raw_client.sets_the_status_for_a_configured_region_configuration_note_for_use_by_rescale_only(
                cloud_account_id,
                workspace_id,
                region,
                status=status,
                core_types=core_types,
                request_options=request_options,
            )
        )
        return _response.data
