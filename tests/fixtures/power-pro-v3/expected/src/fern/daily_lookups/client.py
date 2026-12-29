

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.daily_lookup import DailyLookup
from ..types.paginated_daily_lookups import PaginatedDailyLookups
from .raw_client import AsyncRawDailyLookupsClient, RawDailyLookupsClient
from .types.delete_daily_lookups_id_request_x_admin import DeleteDailyLookupsIdRequestXAdmin
from .types.post_daily_lookups_request_x_admin import PostDailyLookupsRequestXAdmin
from .types.put_daily_lookups_id_request_x_admin import PutDailyLookupsIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class DailyLookupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDailyLookupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDailyLookupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDailyLookupsClient
        """
        return self._raw_client

    def list_all_daily_lookups(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedDailyLookups:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedDailyLookups
            Paginated list of daily lookups

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.daily_lookups.list_all_daily_lookups()
        """
        _response = self._raw_client.list_all_daily_lookups(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def create_a_daily_lookup(
        self,
        *,
        name: str,
        entries: typing.Dict[str, float],
        admin: typing.Optional[PostDailyLookupsRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DailyLookup:
        """
        Create a new daily lookup (admin only)

        Parameters
        ----------
        name : str

        entries : typing.Dict[str, float]

        admin : typing.Optional[PostDailyLookupsRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DailyLookup
            Daily lookup created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.daily_lookups.create_a_daily_lookup(
            name="name",
            entries={"key": 1.1},
        )
        """
        _response = self._raw_client.create_a_daily_lookup(
            name=name, entries=entries, admin=admin, request_options=request_options
        )
        return _response.data

    def get_a_daily_lookup_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DailyLookup:
        """
        Parameters
        ----------
        id : str
            Daily lookup ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DailyLookup
            Daily lookup found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.daily_lookups.get_a_daily_lookup_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_daily_lookup_by_id(id, request_options=request_options)
        return _response.data

    def update_a_daily_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[PutDailyLookupsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        entries: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DailyLookup:
        """
        Update a daily lookup (admin only)

        Parameters
        ----------
        id : str
            Daily lookup ID

        admin : typing.Optional[PutDailyLookupsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        entries : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DailyLookup
            Daily lookup updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.daily_lookups.update_a_daily_lookup(
            id="id",
        )
        """
        _response = self._raw_client.update_a_daily_lookup(
            id, admin=admin, name=name, entries=entries, request_options=request_options
        )
        return _response.data

    def delete_a_daily_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteDailyLookupsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a daily lookup (admin only)

        Parameters
        ----------
        id : str
            Daily lookup ID

        admin : typing.Optional[DeleteDailyLookupsIdRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.daily_lookups.delete_a_daily_lookup(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_daily_lookup(id, admin=admin, request_options=request_options)
        return _response.data


class AsyncDailyLookupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDailyLookupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDailyLookupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDailyLookupsClient
        """
        return self._raw_client

    async def list_all_daily_lookups(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedDailyLookups:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedDailyLookups
            Paginated list of daily lookups

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.daily_lookups.list_all_daily_lookups()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_daily_lookups(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def create_a_daily_lookup(
        self,
        *,
        name: str,
        entries: typing.Dict[str, float],
        admin: typing.Optional[PostDailyLookupsRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DailyLookup:
        """
        Create a new daily lookup (admin only)

        Parameters
        ----------
        name : str

        entries : typing.Dict[str, float]

        admin : typing.Optional[PostDailyLookupsRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DailyLookup
            Daily lookup created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.daily_lookups.create_a_daily_lookup(
                name="name",
                entries={"key": 1.1},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_daily_lookup(
            name=name, entries=entries, admin=admin, request_options=request_options
        )
        return _response.data

    async def get_a_daily_lookup_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DailyLookup:
        """
        Parameters
        ----------
        id : str
            Daily lookup ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DailyLookup
            Daily lookup found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.daily_lookups.get_a_daily_lookup_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_daily_lookup_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_daily_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[PutDailyLookupsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        entries: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DailyLookup:
        """
        Update a daily lookup (admin only)

        Parameters
        ----------
        id : str
            Daily lookup ID

        admin : typing.Optional[PutDailyLookupsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        entries : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DailyLookup
            Daily lookup updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.daily_lookups.update_a_daily_lookup(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_daily_lookup(
            id, admin=admin, name=name, entries=entries, request_options=request_options
        )
        return _response.data

    async def delete_a_daily_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteDailyLookupsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a daily lookup (admin only)

        Parameters
        ----------
        id : str
            Daily lookup ID

        admin : typing.Optional[DeleteDailyLookupsIdRequestXAdmin]
            Set to "true" for admin privileges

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
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.daily_lookups.delete_a_daily_lookup(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_daily_lookup(id, admin=admin, request_options=request_options)
        return _response.data
