

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tailnet_settings import TailnetSettings
from ..types.tailnet_settings_users_role_allowed_to_join_external_tailnets import (
    TailnetSettingsUsersRoleAllowedToJoinExternalTailnets,
)
from .raw_client import AsyncRawTailnetSettingsClient, RawTailnetSettingsClient


OMIT = typing.cast(typing.Any, ...)


class TailnetSettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTailnetSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTailnetSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTailnetSettingsClient
        """
        return self._raw_client

    def get_tailnet_settings(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TailnetSettings:
        """
        Retrieve the settings for a specific tailnet.

        OAuth Scope: `feature_settings:read` - required to view all settings except those governed by the below scopes.

        OAuth Scope: `logs:network:read` - required to view the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings:read` - required to view the `httpsCertificates` setting.

        OAuth Scope: `policy_file:read` - required to view the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TailnetSettings
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tailnet_settings.get_tailnet_settings(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.get_tailnet_settings(tailnet, request_options=request_options)
        return _response.data

    def update_tailnet_settings(
        self,
        tailnet: str,
        *,
        acls_externally_managed_on: typing.Optional[bool] = OMIT,
        acls_external_link: typing.Optional[str] = OMIT,
        devices_approval_on: typing.Optional[bool] = OMIT,
        devices_auto_updates_on: typing.Optional[bool] = OMIT,
        devices_key_duration_days: typing.Optional[int] = OMIT,
        users_approval_on: typing.Optional[bool] = OMIT,
        users_role_allowed_to_join_external_tailnets: typing.Optional[
            TailnetSettingsUsersRoleAllowedToJoinExternalTailnets
        ] = OMIT,
        network_flow_logging_on: typing.Optional[bool] = OMIT,
        regional_routing_on: typing.Optional[bool] = OMIT,
        posture_identity_collection_on: typing.Optional[bool] = OMIT,
        https_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TailnetSettings:
        """
        Update the settings for a specific tailnet.

        OAuth Scope: `feature_settings` - required to update all settings except those governed by the below scopes.

        OAuth Scope: `logs:network` - required to update the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings` - required to update the `httpsCertificates` setting.

        OAuth Scope: `policy_file` - required to update the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        acls_externally_managed_on : typing.Optional[bool]
            Prevents users from editing policies in the admin console to avoid conflicts with external management workflows like GitOps or Terraform.

        acls_external_link : typing.Optional[str]
            Link to the external tailnet policy definition or management solution for this tailnet.

        devices_approval_on : typing.Optional[bool]
            Whether [device approval](/kb/1099/device-approval) is enabled for the tailnet.

        devices_auto_updates_on : typing.Optional[bool]
            Whether [auto updates](/kb/1067/update#auto-updates) are enabled for devices that belong to this tailnet.

        devices_key_duration_days : typing.Optional[int]
            The [key expiry](/kb/1028/key-expiry) duration for devices on this tailnet.

        users_approval_on : typing.Optional[bool]
            Whether [user approval](/kb/1239/user-approval) is enabled for this tailnet.

        users_role_allowed_to_join_external_tailnets : typing.Optional[TailnetSettingsUsersRoleAllowedToJoinExternalTailnets]
            Which user roles are allowed to [join external tailnets](/kb/1271/invite-any-user).

        network_flow_logging_on : typing.Optional[bool]
            Whether [network flog logs](/kb/1219/network-flow-logs) are enabled for the tailnet.

        regional_routing_on : typing.Optional[bool]
            Whether [regional routing](/kb/1115/high-availability#regional-routing) is enabled for the tailnet.

        posture_identity_collection_on : typing.Optional[bool]
            Whether [identity collection](/kb/1326/device-identity) is enabled for [device posture](/kb/1288/device-posture) integrations for the tailnet.

        https_enabled : typing.Optional[bool]
            Whether provisioning of [HTTPS certificates](/kb/1153/enabling-https) is enabled for this tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TailnetSettings
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.tailnet_settings.update_tailnet_settings(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.update_tailnet_settings(
            tailnet,
            acls_externally_managed_on=acls_externally_managed_on,
            acls_external_link=acls_external_link,
            devices_approval_on=devices_approval_on,
            devices_auto_updates_on=devices_auto_updates_on,
            devices_key_duration_days=devices_key_duration_days,
            users_approval_on=users_approval_on,
            users_role_allowed_to_join_external_tailnets=users_role_allowed_to_join_external_tailnets,
            network_flow_logging_on=network_flow_logging_on,
            regional_routing_on=regional_routing_on,
            posture_identity_collection_on=posture_identity_collection_on,
            https_enabled=https_enabled,
            request_options=request_options,
        )
        return _response.data


class AsyncTailnetSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTailnetSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTailnetSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTailnetSettingsClient
        """
        return self._raw_client

    async def get_tailnet_settings(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TailnetSettings:
        """
        Retrieve the settings for a specific tailnet.

        OAuth Scope: `feature_settings:read` - required to view all settings except those governed by the below scopes.

        OAuth Scope: `logs:network:read` - required to view the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings:read` - required to view the `httpsCertificates` setting.

        OAuth Scope: `policy_file:read` - required to view the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TailnetSettings
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tailnet_settings.get_tailnet_settings(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tailnet_settings(tailnet, request_options=request_options)
        return _response.data

    async def update_tailnet_settings(
        self,
        tailnet: str,
        *,
        acls_externally_managed_on: typing.Optional[bool] = OMIT,
        acls_external_link: typing.Optional[str] = OMIT,
        devices_approval_on: typing.Optional[bool] = OMIT,
        devices_auto_updates_on: typing.Optional[bool] = OMIT,
        devices_key_duration_days: typing.Optional[int] = OMIT,
        users_approval_on: typing.Optional[bool] = OMIT,
        users_role_allowed_to_join_external_tailnets: typing.Optional[
            TailnetSettingsUsersRoleAllowedToJoinExternalTailnets
        ] = OMIT,
        network_flow_logging_on: typing.Optional[bool] = OMIT,
        regional_routing_on: typing.Optional[bool] = OMIT,
        posture_identity_collection_on: typing.Optional[bool] = OMIT,
        https_enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TailnetSettings:
        """
        Update the settings for a specific tailnet.

        OAuth Scope: `feature_settings` - required to update all settings except those governed by the below scopes.

        OAuth Scope: `logs:network` - required to update the `networkFlowLoggingOn` setting.

        OAuth Scope: `networking_settings` - required to update the `httpsCertificates` setting.

        OAuth Scope: `policy_file` - required to update the `aclsExternallyManagedOn` & `aclsExternalLink` settings.

        Parameters
        ----------
        tailnet : str
            The tailnet ID.

            Tailnets created before Oct 2025 can still use the legacy ID, but the Tailnet ID is the preferred identifier.

            When specifying a tailnet in the API, you can:

            - Provide a dash (`-`) to reference the default tailnet of the access token being used to make the API call.
              This is the best option for most users.
              Your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/-/..."
              ```

            - Provide the **tailnet ID** found on the **[General Settings](https://login.tailscale.com/admin/settings/general)**
              page of the Tailscale admin console.

              For example, if your tailnet ID name is `T1234CNTRL`, your API calls would start:

              ```sh
              curl "https://api.tailscale.com/api/v2/tailnet/T1234CNTRL/..."
              ```

              Learn more about [tailnet ID](https://tailscale.com/kb/1217/tailnet-name#tailnet-id).

        acls_externally_managed_on : typing.Optional[bool]
            Prevents users from editing policies in the admin console to avoid conflicts with external management workflows like GitOps or Terraform.

        acls_external_link : typing.Optional[str]
            Link to the external tailnet policy definition or management solution for this tailnet.

        devices_approval_on : typing.Optional[bool]
            Whether [device approval](/kb/1099/device-approval) is enabled for the tailnet.

        devices_auto_updates_on : typing.Optional[bool]
            Whether [auto updates](/kb/1067/update#auto-updates) are enabled for devices that belong to this tailnet.

        devices_key_duration_days : typing.Optional[int]
            The [key expiry](/kb/1028/key-expiry) duration for devices on this tailnet.

        users_approval_on : typing.Optional[bool]
            Whether [user approval](/kb/1239/user-approval) is enabled for this tailnet.

        users_role_allowed_to_join_external_tailnets : typing.Optional[TailnetSettingsUsersRoleAllowedToJoinExternalTailnets]
            Which user roles are allowed to [join external tailnets](/kb/1271/invite-any-user).

        network_flow_logging_on : typing.Optional[bool]
            Whether [network flog logs](/kb/1219/network-flow-logs) are enabled for the tailnet.

        regional_routing_on : typing.Optional[bool]
            Whether [regional routing](/kb/1115/high-availability#regional-routing) is enabled for the tailnet.

        posture_identity_collection_on : typing.Optional[bool]
            Whether [identity collection](/kb/1326/device-identity) is enabled for [device posture](/kb/1288/device-posture) integrations for the tailnet.

        https_enabled : typing.Optional[bool]
            Whether provisioning of [HTTPS certificates](/kb/1153/enabling-https) is enabled for this tailnet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TailnetSettings
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.tailnet_settings.update_tailnet_settings(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_tailnet_settings(
            tailnet,
            acls_externally_managed_on=acls_externally_managed_on,
            acls_external_link=acls_external_link,
            devices_approval_on=devices_approval_on,
            devices_auto_updates_on=devices_auto_updates_on,
            devices_key_duration_days=devices_key_duration_days,
            users_approval_on=users_approval_on,
            users_role_allowed_to_join_external_tailnets=users_role_allowed_to_join_external_tailnets,
            network_flow_logging_on=network_flow_logging_on,
            regional_routing_on=regional_routing_on,
            posture_identity_collection_on=posture_identity_collection_on,
            https_enabled=https_enabled,
            request_options=request_options,
        )
        return _response.data
