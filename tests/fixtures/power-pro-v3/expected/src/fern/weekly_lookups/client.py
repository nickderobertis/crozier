

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_weekly_lookups import PaginatedWeeklyLookups
from ..types.weekly_lookup import WeeklyLookup
from .raw_client import AsyncRawWeeklyLookupsClient, RawWeeklyLookupsClient
from .types.delete_weekly_lookups_id_request_x_admin import DeleteWeeklyLookupsIdRequestXAdmin
from .types.post_weekly_lookups_request_x_admin import PostWeeklyLookupsRequestXAdmin
from .types.put_weekly_lookups_id_request_x_admin import PutWeeklyLookupsIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class WeeklyLookupsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWeeklyLookupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWeeklyLookupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWeeklyLookupsClient
        """
        return self._raw_client

    def list_all_weekly_lookups(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedWeeklyLookups:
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
        PaginatedWeeklyLookups
            Paginated list of weekly lookups

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weekly_lookups.list_all_weekly_lookups()
        """
        _response = self._raw_client.list_all_weekly_lookups(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def create_a_weekly_lookup(
        self,
        *,
        name: str,
        entries: typing.Dict[str, float],
        admin: typing.Optional[PostWeeklyLookupsRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WeeklyLookup:
        """
        Create a new weekly lookup (admin only)

        Parameters
        ----------
        name : str

        entries : typing.Dict[str, float]

        admin : typing.Optional[PostWeeklyLookupsRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeeklyLookup
            Weekly lookup created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weekly_lookups.create_a_weekly_lookup(
            name="name",
            entries={"key": 1.1},
        )
        """
        _response = self._raw_client.create_a_weekly_lookup(
            name=name, entries=entries, admin=admin, request_options=request_options
        )
        return _response.data

    def get_a_weekly_lookup_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WeeklyLookup:
        """
        Parameters
        ----------
        id : str
            Weekly lookup ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeeklyLookup
            Weekly lookup found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weekly_lookups.get_a_weekly_lookup_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_weekly_lookup_by_id(id, request_options=request_options)
        return _response.data

    def update_a_weekly_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[PutWeeklyLookupsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        entries: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WeeklyLookup:
        """
        Update a weekly lookup (admin only)

        Parameters
        ----------
        id : str
            Weekly lookup ID

        admin : typing.Optional[PutWeeklyLookupsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        entries : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeeklyLookup
            Weekly lookup updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.weekly_lookups.update_a_weekly_lookup(
            id="id",
        )
        """
        _response = self._raw_client.update_a_weekly_lookup(
            id, admin=admin, name=name, entries=entries, request_options=request_options
        )
        return _response.data

    def delete_a_weekly_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteWeeklyLookupsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a weekly lookup (admin only)

        Parameters
        ----------
        id : str
            Weekly lookup ID

        admin : typing.Optional[DeleteWeeklyLookupsIdRequestXAdmin]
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
        client.weekly_lookups.delete_a_weekly_lookup(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_weekly_lookup(id, admin=admin, request_options=request_options)
        return _response.data


class AsyncWeeklyLookupsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWeeklyLookupsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWeeklyLookupsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWeeklyLookupsClient
        """
        return self._raw_client

    async def list_all_weekly_lookups(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedWeeklyLookups:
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
        PaginatedWeeklyLookups
            Paginated list of weekly lookups

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weekly_lookups.list_all_weekly_lookups()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_weekly_lookups(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def create_a_weekly_lookup(
        self,
        *,
        name: str,
        entries: typing.Dict[str, float],
        admin: typing.Optional[PostWeeklyLookupsRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WeeklyLookup:
        """
        Create a new weekly lookup (admin only)

        Parameters
        ----------
        name : str

        entries : typing.Dict[str, float]

        admin : typing.Optional[PostWeeklyLookupsRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeeklyLookup
            Weekly lookup created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weekly_lookups.create_a_weekly_lookup(
                name="name",
                entries={"key": 1.1},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_weekly_lookup(
            name=name, entries=entries, admin=admin, request_options=request_options
        )
        return _response.data

    async def get_a_weekly_lookup_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> WeeklyLookup:
        """
        Parameters
        ----------
        id : str
            Weekly lookup ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeeklyLookup
            Weekly lookup found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weekly_lookups.get_a_weekly_lookup_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_weekly_lookup_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_weekly_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[PutWeeklyLookupsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        entries: typing.Optional[typing.Dict[str, float]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> WeeklyLookup:
        """
        Update a weekly lookup (admin only)

        Parameters
        ----------
        id : str
            Weekly lookup ID

        admin : typing.Optional[PutWeeklyLookupsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        entries : typing.Optional[typing.Dict[str, float]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        WeeklyLookup
            Weekly lookup updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.weekly_lookups.update_a_weekly_lookup(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_weekly_lookup(
            id, admin=admin, name=name, entries=entries, request_options=request_options
        )
        return _response.data

    async def delete_a_weekly_lookup(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteWeeklyLookupsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a weekly lookup (admin only)

        Parameters
        ----------
        id : str
            Weekly lookup ID

        admin : typing.Optional[DeleteWeeklyLookupsIdRequestXAdmin]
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
            await client.weekly_lookups.delete_a_weekly_lookup(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_weekly_lookup(id, admin=admin, request_options=request_options)
        return _response.data
