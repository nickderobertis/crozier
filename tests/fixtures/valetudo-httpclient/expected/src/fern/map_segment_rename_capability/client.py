

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMapSegmentRenameCapabilityClient, RawMapSegmentRenameCapabilityClient
from .types.put_api_v2robot_capabilities_map_segment_rename_capability_request_action import (
    PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class MapSegmentRenameCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMapSegmentRenameCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMapSegmentRenameCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMapSegmentRenameCapabilityClient
        """
        return self._raw_client

    def rename_map_segment(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction] = OMIT,
        segment_id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction]

        segment_id : typing.Optional[str]

        name : typing.Optional[str]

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
        client.map_segment_rename_capability.rename_map_segment()
        """
        _response = self._raw_client.rename_map_segment(
            action=action, segment_id=segment_id, name=name, request_options=request_options
        )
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
        client.map_segment_rename_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncMapSegmentRenameCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMapSegmentRenameCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMapSegmentRenameCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMapSegmentRenameCapabilityClient
        """
        return self._raw_client

    async def rename_map_segment(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction] = OMIT,
        segment_id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction]

        segment_id : typing.Optional[str]

        name : typing.Optional[str]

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
            await client.map_segment_rename_capability.rename_map_segment()


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_map_segment(
            action=action, segment_id=segment_id, name=name, request_options=request_options
        )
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
            await client.map_segment_rename_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
