

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawZoneCleaningCapabilityClient, RawZoneCleaningCapabilityClient
from .types.get_api_v2robot_capabilities_zone_cleaning_capability_properties_response import (
    GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse,
)
from .types.put_api_v2robot_capabilities_zone_cleaning_capability_request_action import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction,
)
from .types.put_api_v2robot_capabilities_zone_cleaning_capability_request_zones_item import (
    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem,
)


OMIT = typing.cast(typing.Any, ...)


class ZoneCleaningCapabilityClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawZoneCleaningCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawZoneCleaningCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawZoneCleaningCapabilityClient
        """
        return self._raw_client

    def clean_one_or_more_zones(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction] = OMIT,
        zones: typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction]

        zones : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]]
            Zones clean

        iterations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.zone_cleaning_capability import (
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd,
        )

        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.zone_cleaning_capability.clean_one_or_more_zones(
            action=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction.CLEAN,
            zones=[
                PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem(
                    points=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints(
                        p_a=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa(
                            x=2720.0,
                            y=3655.0,
                        ),
                        p_b=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb(
                            x=2850.0,
                            y=3655.0,
                        ),
                        p_c=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc(
                            x=2850.0,
                            y=3705.0,
                        ),
                        p_d=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd(
                            x=2720.0,
                            y=3705.0,
                        ),
                    ),
                )
            ],
            iterations=1.0,
        )
        """
        _response = self._raw_client.clean_one_or_more_zones(
            action=action, zones=zones, iterations=iterations, request_options=request_options
        )
        return _response.data

    def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.zone_cleaning_capability.get_various_capability_related_properties()
        """
        _response = self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data


class AsyncZoneCleaningCapabilityClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawZoneCleaningCapabilityClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawZoneCleaningCapabilityClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawZoneCleaningCapabilityClient
        """
        return self._raw_client

    async def clean_one_or_more_zones(
        self,
        *,
        action: typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction] = OMIT,
        zones: typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]] = OMIT,
        iterations: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        action : typing.Optional[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction]

        zones : typing.Optional[typing.Sequence[PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem]]
            Zones clean

        iterations : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.zone_cleaning_capability import (
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc,
            PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.zone_cleaning_capability.clean_one_or_more_zones(
                action=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestAction.CLEAN,
                zones=[
                    PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItem(
                        points=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPoints(
                            p_a=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPa(
                                x=2720.0,
                                y=3655.0,
                            ),
                            p_b=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPb(
                                x=2850.0,
                                y=3655.0,
                            ),
                            p_c=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPc(
                                x=2850.0,
                                y=3705.0,
                            ),
                            p_d=PutApiV2RobotCapabilitiesZoneCleaningCapabilityRequestZonesItemPointsPd(
                                x=2720.0,
                                y=3705.0,
                            ),
                        ),
                    )
                ],
                iterations=1.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clean_one_or_more_zones(
            action=action, zones=zones, iterations=iterations, request_options=request_options
        )
        return _response.data

    async def get_various_capability_related_properties(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV2RobotCapabilitiesZoneCleaningCapabilityPropertiesResponse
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
            await client.zone_cleaning_capability.get_various_capability_related_properties()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_various_capability_related_properties(request_options=request_options)
        return _response.data
