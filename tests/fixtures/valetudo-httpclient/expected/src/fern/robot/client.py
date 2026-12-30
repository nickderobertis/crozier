

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRobotClient, RawRobotClient
from .types.get_api_v2robot_response import GetApiV2RobotResponse
from .types.get_api_v2robot_state_attributes_response_item import GetApiV2RobotStateAttributesResponseItem
from .types.get_api_v2robot_state_map_response import GetApiV2RobotStateMapResponse
from .types.get_api_v2robot_state_map_sse_response import GetApiV2RobotStateMapSseResponse
from .types.get_api_v2robot_state_response import GetApiV2RobotStateResponse


class RobotClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRobotClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRobotClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRobotClient
        """
        return self._raw_client

    def get_robot_supported_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.robot.get_robot_supported_capabilities()
        """
        _response = self._raw_client.get_robot_supported_capabilities(request_options=request_options)
        return _response.data

    def get_robot_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetApiV2RobotResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.robot.get_robot_info()
        """
        _response = self._raw_client.get_robot_info(request_options=request_options)
        return _response.data

    def get_robot_specific_properties(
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
            A flat key/value object containing 0..* properties that are specific to this robot.

            This can for example be the firmware version.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.robot.get_robot_specific_properties()
        """
        _response = self._raw_client.get_robot_specific_properties(request_options=request_options)
        return _response.data

    def get_robot_state(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetApiV2RobotStateResponse:
        """
        Retrieve the robot state.

        Note! If the map is available, trying this out on Swagger will likely **use lots of RAM and hang your
        browser tab.**

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotStateResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.robot.get_robot_state()
        """
        _response = self._raw_client.get_robot_state(request_options=request_options)
        return _response.data

    def get_robot_state_attributes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotStateAttributesResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotStateAttributesResponseItem]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.robot.get_robot_state_attributes()
        """
        _response = self._raw_client.get_robot_state_attributes(request_options=request_options)
        return _response.data

    def get_robot_map(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotStateMapResponse:
        """
        Retrieve the robot map.

        Note! If the map is available, trying this out on Swagger will likely **use lots of RAM and hang your
        browser tab.**

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotStateMapResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.robot.get_robot_map()
        """
        _response = self._raw_client.get_robot_map(request_options=request_options)
        return _response.data

    def get_robot_state_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[typing.Dict[str, typing.Any]]:
        """
        Retrieve the robot state.

        Note! This endpoint provides SSE events. Swagger does not support it.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.Dict[str, typing.Any]]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.robot.get_robot_state_sse_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.get_robot_state_sse_events(request_options=request_options) as r:
            yield from r.data

    def get_robot_state_attributes_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[typing.Dict[str, typing.Any]]:
        """
        Retrieve the robot state attributes.

        Note! This endpoint provides SSE events. Swagger does not support it.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[typing.Dict[str, typing.Any]]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.robot.get_robot_state_attributes_sse_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.get_robot_state_attributes_sse_events(request_options=request_options) as r:
            yield from r.data

    def get_robot_map_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[GetApiV2RobotStateMapSseResponse]:
        """
        Retrieve the robot map

        Note! This endpoint provides SSE events. Swagger does not support it.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[GetApiV2RobotStateMapSseResponse]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        response = client.robot.get_robot_map_sse_events()
        for chunk in response:
            yield chunk
        """
        with self._raw_client.get_robot_map_sse_events(request_options=request_options) as r:
            yield from r.data


class AsyncRobotClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRobotClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRobotClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRobotClient
        """
        return self._raw_client

    async def get_robot_supported_capabilities(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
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
            await client.robot.get_robot_supported_capabilities()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_robot_supported_capabilities(request_options=request_options)
        return _response.data

    async def get_robot_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetApiV2RobotResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotResponse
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
            await client.robot.get_robot_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_robot_info(request_options=request_options)
        return _response.data

    async def get_robot_specific_properties(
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
            A flat key/value object containing 0..* properties that are specific to this robot.

            This can for example be the firmware version.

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
            await client.robot.get_robot_specific_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_robot_specific_properties(request_options=request_options)
        return _response.data

    async def get_robot_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotStateResponse:
        """
        Retrieve the robot state.

        Note! If the map is available, trying this out on Swagger will likely **use lots of RAM and hang your
        browser tab.**

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotStateResponse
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
            await client.robot.get_robot_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_robot_state(request_options=request_options)
        return _response.data

    async def get_robot_state_attributes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotStateAttributesResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotStateAttributesResponseItem]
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
            await client.robot.get_robot_state_attributes()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_robot_state_attributes(request_options=request_options)
        return _response.data

    async def get_robot_map(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotStateMapResponse:
        """
        Retrieve the robot map.

        Note! If the map is available, trying this out on Swagger will likely **use lots of RAM and hang your
        browser tab.**

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotStateMapResponse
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
            await client.robot.get_robot_map()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_robot_map(request_options=request_options)
        return _response.data

    async def get_robot_state_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[typing.Dict[str, typing.Any]]:
        """
        Retrieve the robot state.

        Note! This endpoint provides SSE events. Swagger does not support it.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.Dict[str, typing.Any]]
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
            response = client.robot.get_robot_state_sse_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.get_robot_state_sse_events(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_robot_state_attributes_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[typing.Dict[str, typing.Any]]:
        """
        Retrieve the robot state attributes.

        Note! This endpoint provides SSE events. Swagger does not support it.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[typing.Dict[str, typing.Any]]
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
            response = client.robot.get_robot_state_attributes_sse_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.get_robot_state_attributes_sse_events(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_robot_map_sse_events(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[GetApiV2RobotStateMapSseResponse]:
        """
        Retrieve the robot map

        Note! This endpoint provides SSE events. Swagger does not support it.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[GetApiV2RobotStateMapSseResponse]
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
            response = client.robot.get_robot_map_sse_events()
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.get_robot_map_sse_events(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
