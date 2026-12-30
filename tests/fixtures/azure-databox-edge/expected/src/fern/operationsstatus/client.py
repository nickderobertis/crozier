

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.job import Job
from .raw_client import AsyncRawOperationsstatusClient, RawOperationsstatusClient


class OperationsstatusClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOperationsstatusClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOperationsstatusClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOperationsstatusClient
        """
        return self._raw_client

    def get(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The job name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            The job details.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.operationsstatus.get(
            subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
            resource_group_name="GroupForEdgeAutomation",
            device_name="testedgedevice",
            name="159a00c7-8543-4343-9435-263ac87df3bb",
            api_version="api-version",
        )
        """
        _response = self._raw_client.get(
            subscription_id,
            resource_group_name,
            device_name,
            name,
            api_version=api_version,
            request_options=request_options,
        )
        return _response.data


class AsyncOperationsstatusClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOperationsstatusClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOperationsstatusClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOperationsstatusClient
        """
        return self._raw_client

    async def get(
        self,
        subscription_id: str,
        resource_group_name: str,
        device_name: str,
        name: str,
        *,
        api_version: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Job:
        """
        Parameters
        ----------
        subscription_id : str
            The subscription ID.

        resource_group_name : str
            The resource group name.

        device_name : str
            The device name.

        name : str
            The job name.

        api_version : str
            The API version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Job
            The job details.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.operationsstatus.get(
                subscription_id="4385cf00-2d3a-425a-832f-f4285b1c9dce",
                resource_group_name="GroupForEdgeAutomation",
                device_name="testedgedevice",
                name="159a00c7-8543-4343-9435-263ac87df3bb",
                api_version="api-version",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get(
            subscription_id,
            resource_group_name,
            device_name,
            name,
            api_version=api_version,
            request_options=request_options,
        )
        return _response.data
