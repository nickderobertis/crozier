

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import (
    AsyncRawCombinedVirtualRestrictionsCapabilityClient,
    RawCombinedVirtualRestrictionsCapabilityClient,
)
from .types.get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response import (
    GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse,
)
from .types.put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem,
)
from .types.put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item import (
    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem,
)


OMIT = typing.cast(typing.Any, ...)


class CombinedVirtualRestrictionsCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCombinedVirtualRestrictionsCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCombinedVirtualRestrictionsCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCombinedVirtualRestrictionsCapabilityClient
        """
        return self._raw_client

    def get_virtual_restrictions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.combined_virtual_restrictions_capability.get_virtual_restrictions()
        """
        _response = self._raw_client.get_virtual_restrictions(request_options=request_options)
        return _response.data

    def set_virtual_restrictions(
        self,
        *,
        virtual_walls: typing.Optional[
            typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem]
        ] = OMIT,
        restricted_zones: typing.Optional[
            typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        virtual_walls : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem]]

        restricted_zones : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.combined_virtual_restrictions_capability import (
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.combined_virtual_restrictions_capability.set_virtual_restrictions(
            virtual_walls=[
                PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem(
                    points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints(
                        p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa(
                            x=3390.0,
                            y=3330.0,
                        ),
                        p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb(
                            x=3538.0,
                            y=3478.0,
                        ),
                    ),
                )
            ],
            restricted_zones=[
                PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem(
                    type=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType.REGULAR,
                    points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints(
                        p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa(
                            x=3175.0,
                            y=2670.0,
                        ),
                        p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb(
                            x=3350.0,
                            y=2670.0,
                        ),
                        p_c=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc(
                            x=3350.0,
                            y=2925.0,
                        ),
                        p_d=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd(
                            x=3175.0,
                            y=2925.0,
                        ),
                    ),
                ),
                PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem(
                    type=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType.MOP,
                    points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints(
                        p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa(
                            x=3140.0,
                            y=3415.0,
                        ),
                        p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb(
                            x=3290.0,
                            y=3415.0,
                        ),
                        p_c=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc(
                            x=3290.0,
                            y=3565.0,
                        ),
                        p_d=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd(
                            x=3140.0,
                            y=3565.0,
                        ),
                    ),
                ),
            ],
        )
        """
        _response = self._raw_client.set_virtual_restrictions(
            virtual_walls=virtual_walls, restricted_zones=restricted_zones, request_options=request_options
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
        client.combined_virtual_restrictions_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncCombinedVirtualRestrictionsCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCombinedVirtualRestrictionsCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCombinedVirtualRestrictionsCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCombinedVirtualRestrictionsCapabilityClient
        """
        return self._raw_client

    async def get_virtual_restrictions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse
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
            await client.combined_virtual_restrictions_capability.get_virtual_restrictions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_virtual_restrictions(request_options=request_options)
        return _response.data

    async def set_virtual_restrictions(
        self,
        *,
        virtual_walls: typing.Optional[
            typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem]
        ] = OMIT,
        restricted_zones: typing.Optional[
            typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        virtual_walls : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem]]

        restricted_zones : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.combined_virtual_restrictions_capability import (
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa,
            PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.combined_virtual_restrictions_capability.set_virtual_restrictions(
                virtual_walls=[
                    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem(
                        points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints(
                            p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa(
                                x=3390.0,
                                y=3330.0,
                            ),
                            p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb(
                                x=3538.0,
                                y=3478.0,
                            ),
                        ),
                    )
                ],
                restricted_zones=[
                    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem(
                        type=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType.REGULAR,
                        points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints(
                            p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa(
                                x=3175.0,
                                y=2670.0,
                            ),
                            p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb(
                                x=3350.0,
                                y=2670.0,
                            ),
                            p_c=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc(
                                x=3350.0,
                                y=2925.0,
                            ),
                            p_d=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd(
                                x=3175.0,
                                y=2925.0,
                            ),
                        ),
                    ),
                    PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem(
                        type=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType.MOP,
                        points=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints(
                            p_a=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa(
                                x=3140.0,
                                y=3415.0,
                            ),
                            p_b=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb(
                                x=3290.0,
                                y=3415.0,
                            ),
                            p_c=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc(
                                x=3290.0,
                                y=3565.0,
                            ),
                            p_d=PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd(
                                x=3140.0,
                                y=3565.0,
                            ),
                        ),
                    ),
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_virtual_restrictions(
            virtual_walls=virtual_walls, restricted_zones=restricted_zones, request_options=request_options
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
            await client.combined_virtual_restrictions_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
