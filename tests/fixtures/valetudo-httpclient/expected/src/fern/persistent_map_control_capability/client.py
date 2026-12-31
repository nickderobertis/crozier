

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawPersistentMapControlCapabilityClient, RawPersistentMapControlCapabilityClient
from .types.get_api_v2robot_capabilities_persistent_map_control_capability_response import (
    GetApiV2RobotCapabilitiesPersistentMapControlCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_persistent_map_control_capability_request_action import (
    PutApiV2RobotCapabilitiesPersistentMapControlCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class PersistentMapControlCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPersistentMapControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPersistentMapControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPersistentMapControlCapabilityClient
        """
        return self._raw_client

    def get_persistent_map_setting(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesPersistentMapControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesPersistentMapControlCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.persistent_map_control_capability.get_persistent_map_setting()
        """
        _response = self._raw_client.get_persistent_map_setting(request_options=request_options)
        return _response.data

    def set_persistent_map_setting(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesPersistentMapControlCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesPersistentMapControlCapabilityRequestAction]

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
        client.persistent_map_control_capability.set_persistent_map_setting()
        """
        _response = self._raw_client.set_persistent_map_setting(action=action, request_options=request_options)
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
        client.persistent_map_control_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncPersistentMapControlCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPersistentMapControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPersistentMapControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPersistentMapControlCapabilityClient
        """
        return self._raw_client

    async def get_persistent_map_setting(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesPersistentMapControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesPersistentMapControlCapabilityResponse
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
            await client.persistent_map_control_capability.get_persistent_map_setting()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_persistent_map_setting(request_options=request_options)
        return _response.data

    async def set_persistent_map_setting(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesPersistentMapControlCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesPersistentMapControlCapabilityRequestAction]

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
            await client.persistent_map_control_capability.set_persistent_map_setting()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_persistent_map_setting(action=action, request_options=request_options)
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
            await client.persistent_map_control_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
