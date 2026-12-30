

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.regional_limits import RegionalLimits
from ..types.regional_time import RegionalTime
from ..types.regional_units import RegionalUnits
from ..types.regional_units_distance import RegionalUnitsDistance
from ..types.regional_units_temperature import RegionalUnitsTemperature
from .raw_client import AsyncRawRegionalClient, RawRegionalClient


OMIT = typing.cast(typing.Any, ...)


class RegionalClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRegionalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRegionalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRegionalClient
        """
        return self._raw_client

    def get_regional_units(self, *, request_options: typing.Optional[RequestOptions] = None) -> RegionalUnits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionalUnits
            Regional units

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.regional.get_regional_units()
        """
        _response = self._raw_client.get_regional_units(request_options=request_options)
        return _response.data

    def post_regional_units(
        self,
        *,
        distance: typing.Optional[RegionalUnitsDistance] = OMIT,
        temperature: typing.Optional[RegionalUnitsTemperature] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        distance : typing.Optional[RegionalUnitsDistance]

        temperature : typing.Optional[RegionalUnitsTemperature]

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
        )
        client.regional.post_regional_units()
        """
        _response = self._raw_client.post_regional_units(
            distance=distance, temperature=temperature, request_options=request_options
        )
        return _response.data

    def get_regional_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> RegionalTime:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionalTime
            Regional units

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.regional.get_regional_time()
        """
        _response = self._raw_client.get_regional_time(request_options=request_options)
        return _response.data

    def post_regional_time(
        self,
        *,
        datetime: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        timeserver: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        datetime : typing.Optional[str]

        timezone : typing.Optional[str]

        timeserver : typing.Optional[str]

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
        )
        client.regional.post_regional_time()
        """
        _response = self._raw_client.post_regional_time(
            datetime=datetime, timezone=timezone, timeserver=timeserver, request_options=request_options
        )
        return _response.data

    def get_regional_limits(self, *, request_options: typing.Optional[RequestOptions] = None) -> RegionalLimits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionalLimits
            Regional units

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.regional.get_regional_limits()
        """
        _response = self._raw_client.get_regional_limits(request_options=request_options)
        return _response.data


class AsyncRegionalClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRegionalClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRegionalClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRegionalClient
        """
        return self._raw_client

    async def get_regional_units(self, *, request_options: typing.Optional[RequestOptions] = None) -> RegionalUnits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionalUnits
            Regional units

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.regional.get_regional_units()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_regional_units(request_options=request_options)
        return _response.data

    async def post_regional_units(
        self,
        *,
        distance: typing.Optional[RegionalUnitsDistance] = OMIT,
        temperature: typing.Optional[RegionalUnitsTemperature] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        distance : typing.Optional[RegionalUnitsDistance]

        temperature : typing.Optional[RegionalUnitsTemperature]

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
        )


        async def main() -> None:
            await client.regional.post_regional_units()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_regional_units(
            distance=distance, temperature=temperature, request_options=request_options
        )
        return _response.data

    async def get_regional_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> RegionalTime:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionalTime
            Regional units

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.regional.get_regional_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_regional_time(request_options=request_options)
        return _response.data

    async def post_regional_time(
        self,
        *,
        datetime: typing.Optional[str] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        timeserver: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        datetime : typing.Optional[str]

        timezone : typing.Optional[str]

        timeserver : typing.Optional[str]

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
        )


        async def main() -> None:
            await client.regional.post_regional_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.post_regional_time(
            datetime=datetime, timezone=timezone, timeserver=timeserver, request_options=request_options
        )
        return _response.data

    async def get_regional_limits(self, *, request_options: typing.Optional[RequestOptions] = None) -> RegionalLimits:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionalLimits
            Regional units

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.regional.get_regional_limits()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_regional_limits(request_options=request_options)
        return _response.data
