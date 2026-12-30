

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMapSegmentEditCapabilityClient, RawMapSegmentEditCapabilityClient
from .types.put_api_v2robot_capabilities_map_segment_edit_capability_request import (
    PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest,
)


OMIT = typing.cast(typing.Any, ...)


class MapSegmentEditCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMapSegmentEditCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMapSegmentEditCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMapSegmentEditCapabilityClient
        """
        return self._raw_client

    def edit_map_segments(
        self,
        *,
        request: PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.map_segment_edit_capability import (
            PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment,
            PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa,
            PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.map_segment_edit_capability.edit_map_segments(
            request=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment(
                segment_id="1",
                p_a=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa(
                    x=3305.0,
                    y=2905.0,
                ),
                p_b=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb(
                    x=3305.0,
                    y=3050.0,
                ),
            ),
        )
        """
        _response = self._raw_client.edit_map_segments(request=request, request_options=request_options)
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
        client.map_segment_edit_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncMapSegmentEditCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMapSegmentEditCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMapSegmentEditCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMapSegmentEditCapabilityClient
        """
        return self._raw_client

    async def edit_map_segments(
        self,
        *,
        request: PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        request : PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.map_segment_edit_capability import (
            PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment,
            PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa,
            PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.map_segment_edit_capability.edit_map_segments(
                request=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequest_SplitSegment(
                    segment_id="1",
                    p_a=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa(
                        x=3305.0,
                        y=2905.0,
                    ),
                    p_b=PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb(
                        x=3305.0,
                        y=3050.0,
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_map_segments(request=request, request_options=request_options)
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
            await client.map_segment_edit_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
