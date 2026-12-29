

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cycle import Cycle
from ..types.paginated_cycles import PaginatedCycles
from .raw_client import AsyncRawCyclesClient, RawCyclesClient
from .types.delete_cycles_id_request_x_admin import DeleteCyclesIdRequestXAdmin
from .types.post_cycles_request_x_admin import PostCyclesRequestXAdmin
from .types.put_cycles_id_request_x_admin import PutCyclesIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class CyclesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCyclesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCyclesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCyclesClient
        """
        return self._raw_client

    def list_all_cycles(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedCycles:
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
        PaginatedCycles
            Paginated list of cycles

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.cycles.list_all_cycles()
        """
        _response = self._raw_client.list_all_cycles(page=page, page_size=page_size, request_options=request_options)
        return _response.data

    def create_a_cycle(
        self,
        *,
        name: str,
        length_weeks: int,
        admin: typing.Optional[PostCyclesRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Cycle:
        """
        Create a new cycle (admin only)

        Parameters
        ----------
        name : str

        length_weeks : int

        admin : typing.Optional[PostCyclesRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cycle
            Cycle created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.cycles.create_a_cycle(
            name="name",
            length_weeks=1,
        )
        """
        _response = self._raw_client.create_a_cycle(
            name=name, length_weeks=length_weeks, admin=admin, request_options=request_options
        )
        return _response.data

    def get_a_cycle_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cycle:
        """
        Parameters
        ----------
        id : str
            Cycle ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cycle
            Cycle found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.cycles.get_a_cycle_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_cycle_by_id(id, request_options=request_options)
        return _response.data

    def update_a_cycle(
        self,
        id: str,
        *,
        admin: typing.Optional[PutCyclesIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        length_weeks: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Cycle:
        """
        Update a cycle (admin only)

        Parameters
        ----------
        id : str
            Cycle ID

        admin : typing.Optional[PutCyclesIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        length_weeks : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cycle
            Cycle updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.cycles.update_a_cycle(
            id="id",
        )
        """
        _response = self._raw_client.update_a_cycle(
            id, admin=admin, name=name, length_weeks=length_weeks, request_options=request_options
        )
        return _response.data

    def delete_a_cycle(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteCyclesIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a cycle (admin only)

        Parameters
        ----------
        id : str
            Cycle ID

        admin : typing.Optional[DeleteCyclesIdRequestXAdmin]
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
        client.cycles.delete_a_cycle(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_cycle(id, admin=admin, request_options=request_options)
        return _response.data


class AsyncCyclesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCyclesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCyclesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCyclesClient
        """
        return self._raw_client

    async def list_all_cycles(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedCycles:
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
        PaginatedCycles
            Paginated list of cycles

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cycles.list_all_cycles()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_cycles(
            page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def create_a_cycle(
        self,
        *,
        name: str,
        length_weeks: int,
        admin: typing.Optional[PostCyclesRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Cycle:
        """
        Create a new cycle (admin only)

        Parameters
        ----------
        name : str

        length_weeks : int

        admin : typing.Optional[PostCyclesRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cycle
            Cycle created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cycles.create_a_cycle(
                name="name",
                length_weeks=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_cycle(
            name=name, length_weeks=length_weeks, admin=admin, request_options=request_options
        )
        return _response.data

    async def get_a_cycle_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Cycle:
        """
        Parameters
        ----------
        id : str
            Cycle ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cycle
            Cycle found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cycles.get_a_cycle_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_cycle_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_cycle(
        self,
        id: str,
        *,
        admin: typing.Optional[PutCyclesIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        length_weeks: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Cycle:
        """
        Update a cycle (admin only)

        Parameters
        ----------
        id : str
            Cycle ID

        admin : typing.Optional[PutCyclesIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        length_weeks : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Cycle
            Cycle updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.cycles.update_a_cycle(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_cycle(
            id, admin=admin, name=name, length_weeks=length_weeks, request_options=request_options
        )
        return _response.data

    async def delete_a_cycle(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteCyclesIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a cycle (admin only)

        Parameters
        ----------
        id : str
            Cycle ID

        admin : typing.Optional[DeleteCyclesIdRequestXAdmin]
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
            await client.cycles.delete_a_cycle(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_cycle(id, admin=admin, request_options=request_options)
        return _response.data
