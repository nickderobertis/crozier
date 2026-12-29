

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_programs import PaginatedPrograms
from ..types.program_detail import ProgramDetail
from ..types.program_list_item import ProgramListItem
from .raw_client import AsyncRawProgramsClient, RawProgramsClient
from .types.delete_programs_id_request_x_admin import DeleteProgramsIdRequestXAdmin
from .types.get_programs_request_sort_by import GetProgramsRequestSortBy
from .types.get_programs_request_sort_order import GetProgramsRequestSortOrder
from .types.post_programs_request_x_admin import PostProgramsRequestXAdmin
from .types.put_programs_id_request_x_admin import PutProgramsIdRequestXAdmin


OMIT = typing.cast(typing.Any, ...)


class ProgramsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProgramsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProgramsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProgramsClient
        """
        return self._raw_client

    def list_all_programs(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetProgramsRequestSortBy] = None,
        sort_order: typing.Optional[GetProgramsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedPrograms:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetProgramsRequestSortBy]

        sort_order : typing.Optional[GetProgramsRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPrograms
            Paginated list of programs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.programs.list_all_programs()
        """
        _response = self._raw_client.list_all_programs(
            page=page, page_size=page_size, sort_by=sort_by, sort_order=sort_order, request_options=request_options
        )
        return _response.data

    def create_a_program(
        self,
        *,
        name: str,
        slug: str,
        cycle_id: str,
        admin: typing.Optional[PostProgramsRequestXAdmin] = None,
        description: typing.Optional[str] = OMIT,
        weekly_lookup_id: typing.Optional[str] = OMIT,
        daily_lookup_id: typing.Optional[str] = OMIT,
        default_rounding: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramListItem:
        """
        Create a new program (admin only)

        Parameters
        ----------
        name : str

        slug : str
            URL-friendly identifier (must be unique)

        cycle_id : str

        admin : typing.Optional[PostProgramsRequestXAdmin]
            Set to "true" for admin privileges

        description : typing.Optional[str]

        weekly_lookup_id : typing.Optional[str]

        daily_lookup_id : typing.Optional[str]

        default_rounding : typing.Optional[float]
            Default weight rounding (e.g., 5.0 for 5lb plates)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramListItem
            Program created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.programs.create_a_program(
            name="name",
            slug="slug",
            cycle_id="cycleId",
        )
        """
        _response = self._raw_client.create_a_program(
            name=name,
            slug=slug,
            cycle_id=cycle_id,
            admin=admin,
            description=description,
            weekly_lookup_id=weekly_lookup_id,
            daily_lookup_id=daily_lookup_id,
            default_rounding=default_rounding,
            request_options=request_options,
        )
        return _response.data

    def get_a_program_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ProgramDetail:
        """
        Get a program by ID with embedded cycle details

        Parameters
        ----------
        id : str
            Program ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramDetail
            Program found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.programs.get_a_program_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_program_by_id(id, request_options=request_options)
        return _response.data

    def update_a_program(
        self,
        id: str,
        *,
        admin: typing.Optional[PutProgramsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        cycle_id: typing.Optional[str] = OMIT,
        weekly_lookup_id: typing.Optional[str] = OMIT,
        daily_lookup_id: typing.Optional[str] = OMIT,
        default_rounding: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramListItem:
        """
        Update a program (admin only)

        Parameters
        ----------
        id : str
            Program ID

        admin : typing.Optional[PutProgramsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        slug : typing.Optional[str]

        description : typing.Optional[str]

        cycle_id : typing.Optional[str]

        weekly_lookup_id : typing.Optional[str]

        daily_lookup_id : typing.Optional[str]

        default_rounding : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramListItem
            Program updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.programs.update_a_program(
            id="id",
        )
        """
        _response = self._raw_client.update_a_program(
            id,
            admin=admin,
            name=name,
            slug=slug,
            description=description,
            cycle_id=cycle_id,
            weekly_lookup_id=weekly_lookup_id,
            daily_lookup_id=daily_lookup_id,
            default_rounding=default_rounding,
            request_options=request_options,
        )
        return _response.data

    def delete_a_program(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteProgramsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a program (admin only)

        Parameters
        ----------
        id : str
            Program ID

        admin : typing.Optional[DeleteProgramsIdRequestXAdmin]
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
        client.programs.delete_a_program(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_program(id, admin=admin, request_options=request_options)
        return _response.data


class AsyncProgramsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProgramsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProgramsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProgramsClient
        """
        return self._raw_client

    async def list_all_programs(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        sort_by: typing.Optional[GetProgramsRequestSortBy] = None,
        sort_order: typing.Optional[GetProgramsRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedPrograms:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        sort_by : typing.Optional[GetProgramsRequestSortBy]

        sort_order : typing.Optional[GetProgramsRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedPrograms
            Paginated list of programs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.programs.list_all_programs()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_programs(
            page=page, page_size=page_size, sort_by=sort_by, sort_order=sort_order, request_options=request_options
        )
        return _response.data

    async def create_a_program(
        self,
        *,
        name: str,
        slug: str,
        cycle_id: str,
        admin: typing.Optional[PostProgramsRequestXAdmin] = None,
        description: typing.Optional[str] = OMIT,
        weekly_lookup_id: typing.Optional[str] = OMIT,
        daily_lookup_id: typing.Optional[str] = OMIT,
        default_rounding: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramListItem:
        """
        Create a new program (admin only)

        Parameters
        ----------
        name : str

        slug : str
            URL-friendly identifier (must be unique)

        cycle_id : str

        admin : typing.Optional[PostProgramsRequestXAdmin]
            Set to "true" for admin privileges

        description : typing.Optional[str]

        weekly_lookup_id : typing.Optional[str]

        daily_lookup_id : typing.Optional[str]

        default_rounding : typing.Optional[float]
            Default weight rounding (e.g., 5.0 for 5lb plates)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramListItem
            Program created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.programs.create_a_program(
                name="name",
                slug="slug",
                cycle_id="cycleId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_program(
            name=name,
            slug=slug,
            cycle_id=cycle_id,
            admin=admin,
            description=description,
            weekly_lookup_id=weekly_lookup_id,
            daily_lookup_id=daily_lookup_id,
            default_rounding=default_rounding,
            request_options=request_options,
        )
        return _response.data

    async def get_a_program_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ProgramDetail:
        """
        Get a program by ID with embedded cycle details

        Parameters
        ----------
        id : str
            Program ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramDetail
            Program found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.programs.get_a_program_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_program_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_program(
        self,
        id: str,
        *,
        admin: typing.Optional[PutProgramsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        slug: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        cycle_id: typing.Optional[str] = OMIT,
        weekly_lookup_id: typing.Optional[str] = OMIT,
        daily_lookup_id: typing.Optional[str] = OMIT,
        default_rounding: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProgramListItem:
        """
        Update a program (admin only)

        Parameters
        ----------
        id : str
            Program ID

        admin : typing.Optional[PutProgramsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        slug : typing.Optional[str]

        description : typing.Optional[str]

        cycle_id : typing.Optional[str]

        weekly_lookup_id : typing.Optional[str]

        daily_lookup_id : typing.Optional[str]

        default_rounding : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProgramListItem
            Program updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.programs.update_a_program(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_program(
            id,
            admin=admin,
            name=name,
            slug=slug,
            description=description,
            cycle_id=cycle_id,
            weekly_lookup_id=weekly_lookup_id,
            daily_lookup_id=daily_lookup_id,
            default_rounding=default_rounding,
            request_options=request_options,
        )
        return _response.data

    async def delete_a_program(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteProgramsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a program (admin only)

        Parameters
        ----------
        id : str
            Program ID

        admin : typing.Optional[DeleteProgramsIdRequestXAdmin]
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
            await client.programs.delete_a_program(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_program(id, admin=admin, request_options=request_options)
        return _response.data
