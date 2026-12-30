

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMapSegmentationCapabilityClient, RawMapSegmentationCapabilityClient
from .types.get_api_v2robot_capabilities_map_segmentation_capability_properties_response import (
    GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse,
)
from .types.get_api_v2robot_capabilities_map_segmentation_capability_response_item import (
    GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem,
)
from .types.put_api_v2robot_capabilities_map_segmentation_capability_request_action import (
    PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction,
)


OMIT = typing.cast(typing.Any, ...)


class MapSegmentationCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMapSegmentationCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMapSegmentationCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMapSegmentationCapabilityClient
        """
        return self._raw_client

    def get_available_map_segments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.map_segmentation_capability.get_available_map_segments()
        """
        _response = self._raw_client.get_available_map_segments(request_options=request_options)
        return _response.data

    def clean_map_segments(
        self,
        *,
        segment_ids: typing.Sequence[str],
        action: typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        custom_order: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        segment_ids : typing.Sequence[str]

        action : typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction]

        iterations : typing.Optional[float]
            The iteration value applies to all specified Segment IDs. Defaults to 1.

        custom_order : typing.Optional[bool]
            Whether or not Segments should be cleaned in order of ID appearance in the Array. Defaults to false. (Needs firmware support)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.map_segmentation_capability import (
            PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.map_segmentation_capability.clean_map_segments(
            action=PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction.START_SEGMENT_ACTION,
            segment_ids=["3", "2", "1"],
            iterations=1.0,
        )
        """
        _response = self._raw_client.clean_map_segments(
            segment_ids=segment_ids,
            action=action,
            iterations=iterations,
            custom_order=custom_order,
            request_options=request_options,
        )
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.map_segmentation_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncMapSegmentationCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMapSegmentationCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMapSegmentationCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMapSegmentationCapabilityClient
        """
        return self._raw_client

    async def get_available_map_segments(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV2RobotCapabilitiesMapSegmentationCapabilityResponseItem]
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
            await client.map_segmentation_capability.get_available_map_segments()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_available_map_segments(request_options=request_options)
        return _response.data

    async def clean_map_segments(
        self,
        *,
        segment_ids: typing.Sequence[str],
        action: typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        custom_order: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        segment_ids : typing.Sequence[str]

        action : typing.Optional[PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction]

        iterations : typing.Optional[float]
            The iteration value applies to all specified Segment IDs. Defaults to 1.

        custom_order : typing.Optional[bool]
            Whether or not Segments should be cleaned in order of ID appearance in the Array. Defaults to false. (Needs firmware support)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.map_segmentation_capability import (
            PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.map_segmentation_capability.clean_map_segments(
                action=PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction.START_SEGMENT_ACTION,
                segment_ids=["3", "2", "1"],
                iterations=1.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clean_map_segments(
            segment_ids=segment_ids,
            action=action,
            iterations=iterations,
            custom_order=custom_order,
            request_options=request_options,
        )
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesMapSegmentationCapabilityPropertiesResponse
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
            await client.map_segmentation_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
