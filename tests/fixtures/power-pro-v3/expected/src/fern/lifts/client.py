

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.lift import Lift
from ..types.paginated_lifts import PaginatedLifts
from .raw_client import AsyncRawLiftsClient, RawLiftsClient
from .types.delete_lifts_id_request_x_admin import DeleteLiftsIdRequestXAdmin
from .types.get_lifts_request_sort_by import GetLiftsRequestSortBy
from .types.get_lifts_request_sort_order import GetLiftsRequestSortOrder
from .types.post_lifts_request_x_admin import PostLiftsRequestXAdmin
from .types.put_lifts_id_request_x_admin import PutLiftsIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class LiftsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLiftsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLiftsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLiftsClient
        """
        return self._raw_client

    def list_all_lifts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetLiftsRequestSortBy] = None,
        sort_order: typing.Optional[GetLiftsRequestSortOrder] = None,
        is_competition_lift: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedLifts:
        """
        List all lifts with pagination

        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetLiftsRequestSortBy]

        sort_order : typing.Optional[GetLiftsRequestSortOrder]

        is_competition_lift : typing.Optional[bool]
            Filter by competition lift status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedLifts
            Paginated list of lifts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lifts.list_all_lifts()
        """
        _response = self._raw_client.list_all_lifts(
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_order=sort_order,
            is_competition_lift=is_competition_lift,
            request_options=request_options,
        )
        return _response.data

    def create_a_lift(
        self,
        *,
        name: str,
        admin: typing.Optional[PostLiftsRequestXAdmin] = None,
        slug: typing.Optional[str] = OMIT,
        is_competition_lift: typing.Optional[bool] = OMIT,
        parent_lift_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Lift:
        """
        Create a new lift (admin only)

        Parameters
        ----------
        name : str
            Lift name

        admin : typing.Optional[PostLiftsRequestXAdmin]
            Set to "true" for admin privileges

        slug : typing.Optional[str]
            URL-friendly identifier (auto-generated from name if omitted)

        is_competition_lift : typing.Optional[bool]
            Whether this is a competition lift

        parent_lift_id : typing.Optional[str]
            Parent lift ID for variations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lifts.create_a_lift(
            name="name",
        )
        """
        _response = self._raw_client.create_a_lift(
            name=name,
            admin=admin,
            slug=slug,
            is_competition_lift=is_competition_lift,
            parent_lift_id=parent_lift_id,
            request_options=request_options,
        )
        return _response.data

    def get_a_lift_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Lift:
        """
        Parameters
        ----------
        id : str
            Lift ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lifts.get_a_lift_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_lift_by_id(id, request_options=request_options)
        return _response.data

    def update_a_lift(
        self,
        id: str,
        *,
        admin: typing.Optional[PutLiftsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        is_competition_lift: typing.Optional[bool] = OMIT,
        parent_lift_id: typing.Optional[str] = OMIT,
        clear_parent_lift: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Lift:
        """
        Update an existing lift (admin only)

        Parameters
        ----------
        id : str
            Lift ID

        admin : typing.Optional[PutLiftsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        slug : typing.Optional[str]

        is_competition_lift : typing.Optional[bool]

        parent_lift_id : typing.Optional[str]

        clear_parent_lift : typing.Optional[bool]
            Set to true to remove parent lift

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lifts.update_a_lift(
            id="id",
        )
        """
        _response = self._raw_client.update_a_lift(
            id,
            admin=admin,
            name=name,
            slug=slug,
            is_competition_lift=is_competition_lift,
            parent_lift_id=parent_lift_id,
            clear_parent_lift=clear_parent_lift,
            request_options=request_options,
        )
        return _response.data

    def delete_a_lift(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteLiftsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a lift (admin only)

        Parameters
        ----------
        id : str
            Lift ID

        admin : typing.Optional[DeleteLiftsIdRequestXAdmin]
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
        client.lifts.delete_a_lift(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_lift(id, admin=admin, request_options=request_options)
        return _response.data

    def get_a_lift_by_slug(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> Lift:
        """
        Parameters
        ----------
        slug : str
            Lift slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.lifts.get_a_lift_by_slug(
            slug="slug",
        )
        """
        _response = self._raw_client.get_a_lift_by_slug(slug, request_options=request_options)
        return _response.data


class AsyncLiftsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLiftsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLiftsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLiftsClient
        """
        return self._raw_client

    async def list_all_lifts(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetLiftsRequestSortBy] = None,
        sort_order: typing.Optional[GetLiftsRequestSortOrder] = None,
        is_competition_lift: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedLifts:
        """
        List all lifts with pagination

        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetLiftsRequestSortBy]

        sort_order : typing.Optional[GetLiftsRequestSortOrder]

        is_competition_lift : typing.Optional[bool]
            Filter by competition lift status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedLifts
            Paginated list of lifts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lifts.list_all_lifts()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_lifts(
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_order=sort_order,
            is_competition_lift=is_competition_lift,
            request_options=request_options,
        )
        return _response.data

    async def create_a_lift(
        self,
        *,
        name: str,
        admin: typing.Optional[PostLiftsRequestXAdmin] = None,
        slug: typing.Optional[str] = OMIT,
        is_competition_lift: typing.Optional[bool] = OMIT,
        parent_lift_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Lift:
        """
        Create a new lift (admin only)

        Parameters
        ----------
        name : str
            Lift name

        admin : typing.Optional[PostLiftsRequestXAdmin]
            Set to "true" for admin privileges

        slug : typing.Optional[str]
            URL-friendly identifier (auto-generated from name if omitted)

        is_competition_lift : typing.Optional[bool]
            Whether this is a competition lift

        parent_lift_id : typing.Optional[str]
            Parent lift ID for variations

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lifts.create_a_lift(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_lift(
            name=name,
            admin=admin,
            slug=slug,
            is_competition_lift=is_competition_lift,
            parent_lift_id=parent_lift_id,
            request_options=request_options,
        )
        return _response.data

    async def get_a_lift_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Lift:
        """
        Parameters
        ----------
        id : str
            Lift ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lifts.get_a_lift_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_lift_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_lift(
        self,
        id: str,
        *,
        admin: typing.Optional[PutLiftsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        is_competition_lift: typing.Optional[bool] = OMIT,
        parent_lift_id: typing.Optional[str] = OMIT,
        clear_parent_lift: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Lift:
        """
        Update an existing lift (admin only)

        Parameters
        ----------
        id : str
            Lift ID

        admin : typing.Optional[PutLiftsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        slug : typing.Optional[str]

        is_competition_lift : typing.Optional[bool]

        parent_lift_id : typing.Optional[str]

        clear_parent_lift : typing.Optional[bool]
            Set to true to remove parent lift

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lifts.update_a_lift(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_lift(
            id,
            admin=admin,
            name=name,
            slug=slug,
            is_competition_lift=is_competition_lift,
            parent_lift_id=parent_lift_id,
            clear_parent_lift=clear_parent_lift,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_lift(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteLiftsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a lift (admin only)

        Parameters
        ----------
        id : str
            Lift ID

        admin : typing.Optional[DeleteLiftsIdRequestXAdmin]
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
            await client.lifts.delete_a_lift(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_lift(id, admin=admin, request_options=request_options)
        return _response.data

    async def get_a_lift_by_slug(self, slug: str, *, request_options: typing.Optional[RequestOptions] = None) -> Lift:
        """
        Parameters
        ----------
        slug : str
            Lift slug

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Lift
            Lift found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lifts.get_a_lift_by_slug(
                slug="slug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_lift_by_slug(slug, request_options=request_options)
        return _response.data
