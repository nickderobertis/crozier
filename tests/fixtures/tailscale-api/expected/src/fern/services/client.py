

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vip_service_approval import VipServiceApproval
from ..types.vip_service_info import VipServiceInfo
from .raw_client import AsyncRawServicesClient, RawServicesClient
from .types.list_service_hosts_response import ListServiceHostsResponse
from .types.list_services_response import ListServicesResponse


OMIT = typing.cast(typing.Any, ...)


class ServicesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawServicesClient
        """
        return self._raw_client

    def list_services(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListServicesResponse:
        """
        List all Services configured for the tailnet. This includes all Services in the "advertised"
        tab of the Services page in the Tailscale admin console.

        OAuth Scope: `services:read`.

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
        ListServicesResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.list_services(
            tailnet="example.com",
        )
        """
        _response = self._raw_client.list_services(tailnet, request_options=request_options)
        return _response.data

    def get_service(
        self, tailnet: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VipServiceInfo:
        """
        Retrieve the details for the specified Service.

        OAuth Scope: `services:read`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceInfo
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.get_service(
            tailnet="example.com",
            service_name="svc:example",
        )
        """
        _response = self._raw_client.get_service(tailnet, service_name, request_options=request_options)
        return _response.data

    def update_service(
        self,
        tailnet: str,
        service_name: str,
        *,
        addrs: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        comment: typing.Optional[str] = OMIT,
        ports: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VipServiceInfo:
        """
        Update or create the specified Service. If the Service does not exist, it will
        create a Service with the provided details. When creating a new Service, the name
        in the request body must match the serviceName path parameter. When updating an existing
        Service, the path parameter is the current name of the Service, and the name in the request
        body can be used to rename the Service.

        OAuth Scope: `services`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        addrs : typing.Optional[typing.Sequence[str]]
            The IP addresses assigned to the Service.

            - For new Services: either unset or a single IPv4 to assign the Service.
            - For existing Services: an IPv4 and an IPv6. The IPv4 can be updated, but not the IPv6.

        name : typing.Optional[str]
            The unique name of the Service.

        comment : typing.Optional[str]
            An optional comment for the Service.

        ports : typing.Optional[typing.Sequence[str]]
            A list of protocol:port pairs to be exposed by the Service.

            The only supported protocol is "tcp" at this time. "do-not-validate" can be used to skip validation.

        tags : typing.Optional[typing.Sequence[str]]
            A list of optional tags associated with the Service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceInfo
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.update_service(
            tailnet="example.com",
            service_name="svc:example",
        )
        """
        _response = self._raw_client.update_service(
            tailnet,
            service_name,
            addrs=addrs,
            name=name,
            comment=comment,
            ports=ports,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def delete_service(
        self, tailnet: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the specified Service from the tailnet.

        OAuth Scope: `services`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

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
        client.services.delete_service(
            tailnet="example.com",
            service_name="svc:example",
        )
        """
        _response = self._raw_client.delete_service(tailnet, service_name, request_options=request_options)
        return _response.data

    def list_service_hosts(
        self, tailnet: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListServiceHostsResponse:
        """
        List all devices that are hosting the specified Service.

        OAuth Scope: `services`, `devices:core`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListServiceHostsResponse
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.list_service_hosts(
            tailnet="example.com",
            service_name="svc:example",
        )
        """
        _response = self._raw_client.list_service_hosts(tailnet, service_name, request_options=request_options)
        return _response.data

    def get_service_device_approval(
        self,
        tailnet: str,
        service_name: str,
        device_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VipServiceApproval:
        """
        Retrieve the approval status of the specified Service on a specific device.

        OAuth Scope: `services`, `devices:core`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceApproval
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.get_service_device_approval(
            tailnet="example.com",
            service_name="svc:example",
            device_id="deviceId",
        )
        """
        _response = self._raw_client.get_service_device_approval(
            tailnet, service_name, device_id, request_options=request_options
        )
        return _response.data

    def update_service_device_approval(
        self,
        tailnet: str,
        service_name: str,
        device_id: str,
        *,
        approved: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VipServiceApproval:
        """
        Update the approval status of the specified Service on a specific device.

        OAuth Scope: `services`, `devices:core`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        approved : typing.Optional[bool]
            Indicates whether to approve or revoke approval for the Service on the device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceApproval
            Successful operation.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.services.update_service_device_approval(
            tailnet="example.com",
            service_name="svc:example",
            device_id="deviceId",
        )
        """
        _response = self._raw_client.update_service_device_approval(
            tailnet, service_name, device_id, approved=approved, request_options=request_options
        )
        return _response.data


class AsyncServicesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawServicesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawServicesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawServicesClient
        """
        return self._raw_client

    async def list_services(
        self, tailnet: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListServicesResponse:
        """
        List all Services configured for the tailnet. This includes all Services in the "advertised"
        tab of the Services page in the Tailscale admin console.

        OAuth Scope: `services:read`.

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
        ListServicesResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.list_services(
                tailnet="example.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_services(tailnet, request_options=request_options)
        return _response.data

    async def get_service(
        self, tailnet: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VipServiceInfo:
        """
        Retrieve the details for the specified Service.

        OAuth Scope: `services:read`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceInfo
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.get_service(
                tailnet="example.com",
                service_name="svc:example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service(tailnet, service_name, request_options=request_options)
        return _response.data

    async def update_service(
        self,
        tailnet: str,
        service_name: str,
        *,
        addrs: typing.Optional[typing.Sequence[str]] = OMIT,
        name: typing.Optional[str] = OMIT,
        comment: typing.Optional[str] = OMIT,
        ports: typing.Optional[typing.Sequence[str]] = OMIT,
        tags: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VipServiceInfo:
        """
        Update or create the specified Service. If the Service does not exist, it will
        create a Service with the provided details. When creating a new Service, the name
        in the request body must match the serviceName path parameter. When updating an existing
        Service, the path parameter is the current name of the Service, and the name in the request
        body can be used to rename the Service.

        OAuth Scope: `services`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        addrs : typing.Optional[typing.Sequence[str]]
            The IP addresses assigned to the Service.

            - For new Services: either unset or a single IPv4 to assign the Service.
            - For existing Services: an IPv4 and an IPv6. The IPv4 can be updated, but not the IPv6.

        name : typing.Optional[str]
            The unique name of the Service.

        comment : typing.Optional[str]
            An optional comment for the Service.

        ports : typing.Optional[typing.Sequence[str]]
            A list of protocol:port pairs to be exposed by the Service.

            The only supported protocol is "tcp" at this time. "do-not-validate" can be used to skip validation.

        tags : typing.Optional[typing.Sequence[str]]
            A list of optional tags associated with the Service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceInfo
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.update_service(
                tailnet="example.com",
                service_name="svc:example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_service(
            tailnet,
            service_name,
            addrs=addrs,
            name=name,
            comment=comment,
            ports=ports,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def delete_service(
        self, tailnet: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the specified Service from the tailnet.

        OAuth Scope: `services`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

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
            await client.services.delete_service(
                tailnet="example.com",
                service_name="svc:example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_service(tailnet, service_name, request_options=request_options)
        return _response.data

    async def list_service_hosts(
        self, tailnet: str, service_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListServiceHostsResponse:
        """
        List all devices that are hosting the specified Service.

        OAuth Scope: `services`, `devices:core`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListServiceHostsResponse
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.list_service_hosts(
                tailnet="example.com",
                service_name="svc:example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_service_hosts(tailnet, service_name, request_options=request_options)
        return _response.data

    async def get_service_device_approval(
        self,
        tailnet: str,
        service_name: str,
        device_id: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VipServiceApproval:
        """
        Retrieve the approval status of the specified Service on a specific device.

        OAuth Scope: `services`, `devices:core`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceApproval
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.get_service_device_approval(
                tailnet="example.com",
                service_name="svc:example",
                device_id="deviceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_service_device_approval(
            tailnet, service_name, device_id, request_options=request_options
        )
        return _response.data

    async def update_service_device_approval(
        self,
        tailnet: str,
        service_name: str,
        device_id: str,
        *,
        approved: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VipServiceApproval:
        """
        Update the approval status of the specified Service on a specific device.

        OAuth Scope: `services`, `devices:core`.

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

        service_name : str
            The unique name of a Service. The name should be prefixed with "svc:". It should be unique
            across the tailnet, so names already used for a machine cannot be reused for a Service.

        device_id : str
            ID of the device. Using the device's `nodeId` is preferred, but its numeric `id` value can also be used.

        approved : typing.Optional[bool]
            Indicates whether to approve or revoke approval for the Service on the device.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VipServiceApproval
            Successful operation.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.services.update_service_device_approval(
                tailnet="example.com",
                service_name="svc:example",
                device_id="deviceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_service_device_approval(
            tailnet, service_name, device_id, approved=approved, request_options=request_options
        )
        return _response.data
