

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMapResetCapabilityClient, RawMapResetCapabilityClient
from .types.put_api_v2robot_capabilities_map_reset_capability_request_action import (
    PutApiV2RobotCapabilitiesMapResetCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class MapResetCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMapResetCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMapResetCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMapResetCapabilityClient
        """
        return self._raw_client

    def reset_map(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesMapResetCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesMapResetCapabilityRequestAction]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.map_reset_capability.reset_map()
        """
        _response = self._raw_client.reset_map(action=action, request_options=request_options)
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.map_reset_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncMapResetCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMapResetCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMapResetCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMapResetCapabilityClient
        """
        return self._raw_client

    async def reset_map(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesMapResetCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesMapResetCapabilityRequestAction]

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
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.map_reset_capability.reset_map()


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_map(action=action, request_options=request_options)
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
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
            await client.map_reset_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
