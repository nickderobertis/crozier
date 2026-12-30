

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.action_response import ActionResponse
from ..types.generic_object import GenericObject
from ..types.home import Home
from ..types.home_list import HomeList
from .raw_client import AsyncRawHomesClient, RawHomesClient


OMIT = typing.cast(typing.Any, ...)


class HomesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawHomesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawHomesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawHomesClient
        """
        return self._raw_client

    def list_homes(self, *, request_options: typing.Optional[RequestOptions] = None) -> HomeList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HomeList
            Home list or home summaries.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.list_homes()
        """
        _response = self._raw_client.list_homes(request_options=request_options)
        return _response.data

    def create_home(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.create_home(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_home(request=request, request_options=request_options)
        return _response.data

    def get_home(self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Home:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Home
            Home state and configuration. The response includes current device
            attributes under rooms[].devices[].attributes[], including values
            such as on, dimLevel, and thermostat setpoints when supported by a
            device.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.get_home(
            home_id="homeId",
        )
        """
        _response = self._raw_client.get_home(home_id, request_options=request_options)
        return _response.data

    def delete_home(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.delete_home(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.delete_home(home_id, request=request, request_options=request_options)
        return _response.data

    def update_home(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.update_home(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_home(home_id, request=request, request_options=request_options)
        return _response.data

    def update_active_profile(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.update_active_profile(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_active_profile(home_id, request=request, request_options=request_options)
        return _response.data

    def update_home_arc(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.update_home_arc(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_home_arc(home_id, request=request, request_options=request_options)
        return _response.data

    def update_home_settings(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.homes.update_home_settings(
            home_id="homeId",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_home_settings(home_id, request=request, request_options=request_options)
        return _response.data


class AsyncHomesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawHomesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawHomesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawHomesClient
        """
        return self._raw_client

    async def list_homes(self, *, request_options: typing.Optional[RequestOptions] = None) -> HomeList:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HomeList
            Home list or home summaries.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.list_homes()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_homes(request_options=request_options)
        return _response.data

    async def create_home(
        self, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.create_home(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_home(request=request, request_options=request_options)
        return _response.data

    async def get_home(self, home_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Home:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Home
            Home state and configuration. The response includes current device
            attributes under rooms[].devices[].attributes[], including values
            such as on, dimLevel, and thermostat setpoints when supported by a
            device.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.get_home(
                home_id="homeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_home(home_id, request_options=request_options)
        return _response.data

    async def delete_home(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Destructive operation; listed from the app client, not exercised by this integration.

        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.delete_home(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_home(home_id, request=request, request_options=request_options)
        return _response.data

    async def update_home(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.update_home(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_home(home_id, request=request, request_options=request_options)
        return _response.data

    async def update_active_profile(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.update_active_profile(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_active_profile(
            home_id, request=request, request_options=request_options
        )
        return _response.data

    async def update_home_arc(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.update_home_arc(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_home_arc(home_id, request=request, request_options=request_options)
        return _response.data

    async def update_home_settings(
        self, home_id: str, *, request: GenericObject, request_options: typing.Optional[RequestOptions] = None
    ) -> ActionResponse:
        """
        Parameters
        ----------
        home_id : str
            Eva home identifier.

        request : GenericObject

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ActionResponse
            Accepted for asynchronous processing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.homes.update_home_settings(
                home_id="homeId",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_home_settings(
            home_id, request=request, request_options=request_options
        )
        return _response.data
