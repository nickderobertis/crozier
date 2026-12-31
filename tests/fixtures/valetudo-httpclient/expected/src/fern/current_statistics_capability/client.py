

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCurrentStatisticsCapabilityClient, RawCurrentStatisticsCapabilityClient
from .types.get_api_v2robot_capabilities_current_statistics_capability_properties_response import (
    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse,
)
from .types.get_api_v2robot_capabilities_current_statistics_capability_response_item import (
    GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem,
)


class CurrentStatisticsCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCurrentStatisticsCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCurrentStatisticsCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCurrentStatisticsCapabilityClient
        """
        return self._raw_client

    def get_statistics_about_the_current_or_last_task(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.current_statistics_capability.get_statistics_about_the_current_or_last_task()
        """
        _response = self._raw_client.get_statistics_about_the_current_or_last_task(request_options=request_options)
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.current_statistics_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncCurrentStatisticsCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCurrentStatisticsCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCurrentStatisticsCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCurrentStatisticsCapabilityClient
        """
        return self._raw_client

    async def get_statistics_about_the_current_or_last_task(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityResponseItem]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.current_statistics_capability.get_statistics_about_the_current_or_last_task()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_statistics_about_the_current_or_last_task(
            request_options=request_options
        )
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesCurrentStatisticsCapabilityPropertiesResponse
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.current_statistics_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
