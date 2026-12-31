

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCarpetModeControlCapabilityClient, RawCarpetModeControlCapabilityClient
from .types.get_api_v2robot_capabilities_carpet_mode_control_capability_response import (
    GetApiV2RobotCapabilitiesCarpetModeControlCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_carpet_mode_control_capability_request_action import (
    PutApiV2RobotCapabilitiesCarpetModeControlCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class CarpetModeControlCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCarpetModeControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCarpetModeControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCarpetModeControlCapabilityClient
        """
        return self._raw_client

    def get_carpet_mode_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesCarpetModeControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesCarpetModeControlCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.carpet_mode_control_capability.get_carpet_mode_settings()
        """
        _response = self._raw_client.get_carpet_mode_settings(request_options=request_options)
        return _response.data

    def set_carpet_mode_settings(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesCarpetModeControlCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesCarpetModeControlCapabilityRequestAction]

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
        client.carpet_mode_control_capability.set_carpet_mode_settings()
        """
        _response = self._raw_client.set_carpet_mode_settings(action=action, request_options=request_options)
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
        client.carpet_mode_control_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncCarpetModeControlCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCarpetModeControlCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCarpetModeControlCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCarpetModeControlCapabilityClient
        """
        return self._raw_client

    async def get_carpet_mode_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesCarpetModeControlCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesCarpetModeControlCapabilityResponse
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
            await client.carpet_mode_control_capability.get_carpet_mode_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_carpet_mode_settings(request_options=request_options)
        return _response.data

    async def set_carpet_mode_settings(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesCarpetModeControlCapabilityRequestAction] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesCarpetModeControlCapabilityRequestAction]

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
            await client.carpet_mode_control_capability.set_carpet_mode_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_carpet_mode_settings(action=action, request_options=request_options)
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
            await client.carpet_mode_control_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
