

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.posture_integration import PostureIntegration
from ..types.posture_integration_provider import PostureIntegrationProvider
from ..types.posture_integration_status import PostureIntegrationStatus
from .raw_client import AsyncRawDevicePostureClient, RawDevicePostureClient
from .types.get_posture_integrations_response import GetPostureIntegrationsResponse


OMIT = typing.cast(typing.Any, ...)


class DevicePostureClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDevicePostureClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDevicePostureClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDevicePostureClient
        """
        return self._raw_client

    def get_posture_integrations(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPostureIntegrationsResponse:
        """
        List all of the posture integrations for a tailnet.

        OAuth Scope: `feature_settings:read`.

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
        GetPostureIntegrationsResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_posture.get_posture_integrations(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.get_posture_integrations(tailnet, request_options=request_options)
        return _response.data

    def create_posture_integration(
        self,
        tailnet: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostureIntegration:
        """
        Create a posture integration, returning the resulting [PostureIntegration](#model/postureintegration).

        Must include `provider` and `clientSecret`.

        Currently, only one integration for each provider is supported.

        OAuth Scope: `feature_settings`.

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

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostureIntegration
            Successful operation.

        Examples
        --------
        from fern import FernApi, PostureIntegrationProvider

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_posture.create_posture_integration(
            tailnet="example.com",
            provider=PostureIntegrationProvider.INTUNE,
            cloud_id="global",
            client_id="93013672-b00c-4344-80ca-7ecf74f9dce1",
            tenant_id="d1ae389b-5207-43a2-afca-2de6b03ac7e3",
            client_secret="as32598d#@%asdf",
        )
        """
        _response = self._raw_client.create_posture_integration(
            tailnet,
            provider=provider,
            cloud_id=cloud_id,
            client_id=client_id,
            tenant_id=tenant_id,
            client_secret=client_secret,
            id=id,
            config_updated=config_updated,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def get_posture_integration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostureIntegration:
        """
        Gets the posture integration identified by `{id}`.

        OAuth Scope: `feature_settings:read`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostureIntegration
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_posture.get_posture_integration(
            id="p56wQiqrn7mfDEVEL",
        )
        """
        _response = self._raw_client.get_posture_integration(id, request_options=request_options)
        return _response.data

    def delete_posture_integration(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a specific posture integration.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_posture.delete_posture_integration(
            id="p56wQiqrn7mfDEVEL",
        )
        """
        _response = self._raw_client.delete_posture_integration(id, request_options=request_options)
        return _response.data

    def update_posture_integration(
        self,
        id_: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostureIntegration:
        """
        Updates the posture integration identified by `{id}`. You may omit the `clientSecret` from your request to retain the previously configured `clientSecret`.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id_ : str
            Unique identifier for a posture integration.

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostureIntegration
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.device_posture.update_posture_integration(
            id_="p56wQiqrn7mfDEVEL",
            cloud_id="global",
            client_id="93013672-b00c-4344-80ca-7ecf74f9dce1",
            tenant_id="d1ae389b-5207-43a2-afca-2de6b03ac7e3",
            client_secret="as32598d#@%asdf",
        )
        """
        _response = self._raw_client.update_posture_integration(
            id_,
            provider=provider,
            cloud_id=cloud_id,
            client_id=client_id,
            tenant_id=tenant_id,
            client_secret=client_secret,
            id=id,
            config_updated=config_updated,
            status=status,
            request_options=request_options,
        )
        return _response.data


class AsyncDevicePostureClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDevicePostureClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDevicePostureClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDevicePostureClient
        """
        return self._raw_client

    async def get_posture_integrations(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPostureIntegrationsResponse:
        """
        List all of the posture integrations for a tailnet.

        OAuth Scope: `feature_settings:read`.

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
        GetPostureIntegrationsResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_posture.get_posture_integrations(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_posture_integrations(tailnet, request_options=request_options)
        return _response.data

    async def create_posture_integration(
        self,
        tailnet: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostureIntegration:
        """
        Create a posture integration, returning the resulting [PostureIntegration](#model/postureintegration).

        Must include `provider` and `clientSecret`.

        Currently, only one integration for each provider is supported.

        OAuth Scope: `feature_settings`.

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

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostureIntegration
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, PostureIntegrationProvider

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_posture.create_posture_integration(
                tailnet="example.com",
                provider=PostureIntegrationProvider.INTUNE,
                cloud_id="global",
                client_id="93013672-b00c-4344-80ca-7ecf74f9dce1",
                tenant_id="d1ae389b-5207-43a2-afca-2de6b03ac7e3",
                client_secret="as32598d#@%asdf",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_posture_integration(
            tailnet,
            provider=provider,
            cloud_id=cloud_id,
            client_id=client_id,
            tenant_id=tenant_id,
            client_secret=client_secret,
            id=id,
            config_updated=config_updated,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def get_posture_integration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostureIntegration:
        """
        Gets the posture integration identified by `{id}`.

        OAuth Scope: `feature_settings:read`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostureIntegration
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_posture.get_posture_integration(
                id="p56wQiqrn7mfDEVEL",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_posture_integration(id, request_options=request_options)
        return _response.data

    async def delete_posture_integration(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific posture integration.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id : str
            Unique identifier for a posture integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_posture.delete_posture_integration(
                id="p56wQiqrn7mfDEVEL",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_posture_integration(id, request_options=request_options)
        return _response.data

    async def update_posture_integration(
        self,
        id_: str,
        *,
        provider: typing.Optional[PostureIntegrationProvider] = OMIT,
        cloud_id: typing.Optional[str] = OMIT,
        client_id: typing.Optional[str] = OMIT,
        tenant_id: typing.Optional[str] = OMIT,
        client_secret: typing.Optional[str] = OMIT,
        id: typing.Optional[str] = OMIT,
        config_updated: typing.Optional[str] = OMIT,
        status: typing.Optional[PostureIntegrationStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostureIntegration:
        """
        Updates the posture integration identified by `{id}`. You may omit the `clientSecret` from your request to retain the previously configured `clientSecret`.

        OAuth Scope: `feature_settings`.

        Parameters
        ----------
        id_ : str
            Unique identifier for a posture integration.

        provider : typing.Optional[PostureIntegrationProvider]
            The device posture provider.

            Required on POST requests, ignored on PATCH requests.

        cloud_id : typing.Optional[str]
            Identifies which of the provider's clouds to integrate with.

            - For CrowdStrike Falcon, it will be one of `us-1`, `us-2`, `eu-1` or `us-gov`.
            - For Microsoft Intune, it will be one of `global` or `us-gov`.
            - For Jamf Pro, Kandji and Sentinel One, it is the FQDN of your subdomain, for example `mydomain.sentinelone.net`.
            - For Kolide, this is left blank.

        client_id : typing.Optional[str]
            Unique identifier for your client.

            - For Microsoft Intune, it will be your application's UUID.
            - For CrowdStrike Falcon and Jamf Pro, it will be your client id.
            - For Kandji, Kolide and Sentinel One, this is left blank.

        tenant_id : typing.Optional[str]
            The Microsoft Intune directory (tenant) ID. For other providers, this is left blank.

        client_secret : typing.Optional[str]
            The secret (auth key, token, etc.) used to authenticate with the provider.

            Required when creating a new integration, may be omitted when updating an existing integration, in which case we retain the existing password.

        id : typing.Optional[str]
            A unique identifier for the integration (generated by the system).

        config_updated : typing.Optional[str]
            Timestamp of the last time this configuration was updated, in RFC 3339 format.

        status : typing.Optional[PostureIntegrationStatus]
            Most recent status for this integration.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostureIntegration
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.device_posture.update_posture_integration(
                id_="p56wQiqrn7mfDEVEL",
                cloud_id="global",
                client_id="93013672-b00c-4344-80ca-7ecf74f9dce1",
                tenant_id="d1ae389b-5207-43a2-afca-2de6b03ac7e3",
                client_secret="as32598d#@%asdf",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_posture_integration(
            id_,
            provider=provider,
            cloud_id=cloud_id,
            client_id=client_id,
            tenant_id=tenant_id,
            client_secret=client_secret,
            id=id,
            config_updated=config_updated,
            status=status,
            request_options=request_options,
        )
        return _response.data
