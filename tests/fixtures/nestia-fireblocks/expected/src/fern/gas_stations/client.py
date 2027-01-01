

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.gas_station_properties_response import GasStationPropertiesResponse
from .raw_client import AsyncRawGasStationsClient, RawGasStationsClient


OMIT = typing.cast(typing.Any, ...)


class GasStationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGasStationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGasStationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGasStationsClient
        """
        return self._raw_client

    def get_gas_station_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GasStationPropertiesResponse:
        """
        Returns gas station settings and ETH balance.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GasStationPropertiesResponse
            Gas Station properties

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gas_stations.get_gas_station_settings()
        """
        _response = self._raw_client.get_gas_station_settings(request_options=request_options)
        return _response.data

    def get_gas_station_settings_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GasStationPropertiesResponse:
        """
        Returns gas station settings and balances for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GasStationPropertiesResponse
            Gas Station properties

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gas_stations.get_gas_station_settings_by_asset(
            asset_id="assetId",
        )
        """
        _response = self._raw_client.get_gas_station_settings_by_asset(asset_id, request_options=request_options)
        return _response.data

    def edit_gas_station_settings(
        self,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Configures gas station settings for ETH.

        Parameters
        ----------
        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gas_stations.edit_gas_station_settings()
        """
        _response = self._raw_client.edit_gas_station_settings(
            gas_threshold=gas_threshold, gas_cap=gas_cap, max_gas_price=max_gas_price, request_options=request_options
        )
        return _response.data

    def edit_gas_station_settings_for_an_asset(
        self,
        asset_id: str,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Configures gas station settings for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.gas_stations.edit_gas_station_settings_for_an_asset(
            asset_id="assetId",
        )
        """
        _response = self._raw_client.edit_gas_station_settings_for_an_asset(
            asset_id,
            gas_threshold=gas_threshold,
            gas_cap=gas_cap,
            max_gas_price=max_gas_price,
            request_options=request_options,
        )
        return _response.data


class AsyncGasStationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGasStationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGasStationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGasStationsClient
        """
        return self._raw_client

    async def get_gas_station_settings(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GasStationPropertiesResponse:
        """
        Returns gas station settings and ETH balance.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GasStationPropertiesResponse
            Gas Station properties

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gas_stations.get_gas_station_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_gas_station_settings(request_options=request_options)
        return _response.data

    async def get_gas_station_settings_by_asset(
        self, asset_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GasStationPropertiesResponse:
        """
        Returns gas station settings and balances for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GasStationPropertiesResponse
            Gas Station properties

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gas_stations.get_gas_station_settings_by_asset(
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_gas_station_settings_by_asset(asset_id, request_options=request_options)
        return _response.data

    async def edit_gas_station_settings(
        self,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Configures gas station settings for ETH.

        Parameters
        ----------
        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gas_stations.edit_gas_station_settings()


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_gas_station_settings(
            gas_threshold=gas_threshold, gas_cap=gas_cap, max_gas_price=max_gas_price, request_options=request_options
        )
        return _response.data

    async def edit_gas_station_settings_for_an_asset(
        self,
        asset_id: str,
        *,
        gas_threshold: typing.Optional[str] = OMIT,
        gas_cap: typing.Optional[str] = OMIT,
        max_gas_price: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Configures gas station settings for a requested asset.

        Parameters
        ----------
        asset_id : str
            The ID of the asset

        gas_threshold : typing.Optional[str]

        gas_cap : typing.Optional[str]

        max_gas_price : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.gas_stations.edit_gas_station_settings_for_an_asset(
                asset_id="assetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_gas_station_settings_for_an_asset(
            asset_id,
            gas_threshold=gas_threshold,
            gas_cap=gas_cap,
            max_gas_price=max_gas_price,
            request_options=request_options,
        )
        return _response.data
