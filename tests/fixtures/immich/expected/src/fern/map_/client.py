

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.map_marker_response_dto import MapMarkerResponseDto
from ..types.map_reverse_geocode_response_dto import MapReverseGeocodeResponseDto
from .raw_client import AsyncRawMapClient, RawMapClient


class MapClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMapClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMapClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMapClient
        """
        return self._raw_client

    def get_map_markers(
        self,
        *,
        file_created_after: typing.Optional[dt.datetime] = None,
        file_created_before: typing.Optional[dt.datetime] = None,
        is_archived: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_shared_albums: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MapMarkerResponseDto]:
        """
        Retrieve a list of latitude and longitude coordinates for every asset with location data.

        Parameters
        ----------
        file_created_after : typing.Optional[dt.datetime]
            Filter assets created after this date

        file_created_before : typing.Optional[dt.datetime]
            Filter assets created before this date

        is_archived : typing.Optional[bool]
            Filter by archived status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        with_partners : typing.Optional[bool]
            Include partner assets

        with_shared_albums : typing.Optional[bool]
            Include shared album assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapMarkerResponseDto]


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.map_.get_map_markers(
            file_created_after=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
            file_created_before=datetime.datetime.fromisoformat(
                "2024-01-01 00:00:00+00:00",
            ),
        )
        """
        _response = self._raw_client.get_map_markers(
            file_created_after=file_created_after,
            file_created_before=file_created_before,
            is_archived=is_archived,
            is_favorite=is_favorite,
            with_partners=with_partners,
            with_shared_albums=with_shared_albums,
            request_options=request_options,
        )
        return _response.data

    def reverse_geocode(
        self, *, lat: float, lon: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MapReverseGeocodeResponseDto]:
        """
        Retrieve location information (e.g., city, country) for given latitude and longitude coordinates.

        Parameters
        ----------
        lat : float
            Latitude (-90 to 90)

        lon : float
            Longitude (-180 to 180)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapReverseGeocodeResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.map_.reverse_geocode(
            lat=1.1,
            lon=1.1,
        )
        """
        _response = self._raw_client.reverse_geocode(lat=lat, lon=lon, request_options=request_options)
        return _response.data


class AsyncMapClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMapClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMapClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMapClient
        """
        return self._raw_client

    async def get_map_markers(
        self,
        *,
        file_created_after: typing.Optional[dt.datetime] = None,
        file_created_before: typing.Optional[dt.datetime] = None,
        is_archived: typing.Optional[bool] = None,
        is_favorite: typing.Optional[bool] = None,
        with_partners: typing.Optional[bool] = None,
        with_shared_albums: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[MapMarkerResponseDto]:
        """
        Retrieve a list of latitude and longitude coordinates for every asset with location data.

        Parameters
        ----------
        file_created_after : typing.Optional[dt.datetime]
            Filter assets created after this date

        file_created_before : typing.Optional[dt.datetime]
            Filter assets created before this date

        is_archived : typing.Optional[bool]
            Filter by archived status

        is_favorite : typing.Optional[bool]
            Filter by favorite status

        with_partners : typing.Optional[bool]
            Include partner assets

        with_shared_albums : typing.Optional[bool]
            Include shared album assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapMarkerResponseDto]


        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.map_.get_map_markers(
                file_created_after=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
                file_created_before=datetime.datetime.fromisoformat(
                    "2024-01-01 00:00:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_map_markers(
            file_created_after=file_created_after,
            file_created_before=file_created_before,
            is_archived=is_archived,
            is_favorite=is_favorite,
            with_partners=with_partners,
            with_shared_albums=with_shared_albums,
            request_options=request_options,
        )
        return _response.data

    async def reverse_geocode(
        self, *, lat: float, lon: float, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[MapReverseGeocodeResponseDto]:
        """
        Retrieve location information (e.g., city, country) for given latitude and longitude coordinates.

        Parameters
        ----------
        lat : float
            Latitude (-90 to 90)

        lon : float
            Longitude (-180 to 180)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[MapReverseGeocodeResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.map_.reverse_geocode(
                lat=1.1,
                lon=1.1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reverse_geocode(lat=lat, lon=lon, request_options=request_options)
        return _response.data
