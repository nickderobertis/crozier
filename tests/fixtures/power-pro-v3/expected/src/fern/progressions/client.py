

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_progressions import PaginatedProgressions
from ..types.progression import Progression
from .raw_client import AsyncRawProgressionsClient, RawProgressionsClient
from .types.create_progression_request_type import CreateProgressionRequestType
from .types.delete_progressions_id_request_x_admin import DeleteProgressionsIdRequestXAdmin
from .types.get_progressions_request_type import GetProgressionsRequestType
from .types.post_progressions_request_x_admin import PostProgressionsRequestXAdmin
from .types.put_progressions_id_request_x_admin import PutProgressionsIdRequestXAdmin
from .types.update_progression_request_type import UpdateProgressionRequestType


OMIT = typing.cast(typing.Any, ...)


class ProgressionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProgressionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProgressionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProgressionsClient
        """
        return self._raw_client

    def list_all_progressions(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        type: typing.Optional[GetProgressionsRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedProgressions:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        type : typing.Optional[GetProgressionsRequestType]
            Filter by progression type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedProgressions
            Paginated list of progressions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.progressions.list_all_progressions()
        """
        _response = self._raw_client.list_all_progressions(
            page=page, page_size=page_size, type=type, request_options=request_options
        )
        return _response.data

    def create_a_progression(
        self,
        *,
        name: str,
        type: CreateProgressionRequestType,
        parameters: typing.Dict[str, typing.Any],
        admin: typing.Optional[PostProgressionsRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Progression:
        """
        Create a new progression (admin only)

        Parameters
        ----------
        name : str

        type : CreateProgressionRequestType

        parameters : typing.Dict[str, typing.Any]

        admin : typing.Optional[PostProgressionsRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Progression
            Progression created

        Examples
        --------
        from fern.progressions import CreateProgressionRequestType

        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.progressions.create_a_progression(
            name="name",
            type=CreateProgressionRequestType.LINEAR,
            parameters={"key": "value"},
        )
        """
        _response = self._raw_client.create_a_progression(
            name=name, type=type, parameters=parameters, admin=admin, request_options=request_options
        )
        return _response.data

    def get_a_progression_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Progression:
        """
        Parameters
        ----------
        id : str
            Progression ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Progression
            Progression found

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.progressions.get_a_progression_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_a_progression_by_id(id, request_options=request_options)
        return _response.data

    def update_a_progression(
        self,
        id: str,
        *,
        admin: typing.Optional[PutProgressionsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[UpdateProgressionRequestType] = OMIT,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Progression:
        """
        Update a progression (admin only)

        Parameters
        ----------
        id : str
            Progression ID

        admin : typing.Optional[PutProgressionsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        type : typing.Optional[UpdateProgressionRequestType]

        parameters : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Progression
            Progression updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )
        client.progressions.update_a_progression(
            id="id",
        )
        """
        _response = self._raw_client.update_a_progression(
            id, admin=admin, name=name, type=type, parameters=parameters, request_options=request_options
        )
        return _response.data

    def delete_a_progression(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteProgressionsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a progression (admin only)

        Parameters
        ----------
        id : str
            Progression ID

        admin : typing.Optional[DeleteProgressionsIdRequestXAdmin]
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
        client.progressions.delete_a_progression(
            id="id",
        )
        """
        _response = self._raw_client.delete_a_progression(id, admin=admin, request_options=request_options)
        return _response.data


class AsyncProgressionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProgressionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProgressionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProgressionsClient
        """
        return self._raw_client

    async def list_all_progressions(
        self,
        *,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        type: typing.Optional[GetProgressionsRequestType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedProgressions:
        """
        Parameters
        ----------
        page : typing.Optional[int]
            Page number (1-indexed)

        page_size : typing.Optional[int]
            Items per page (max 100)

        type : typing.Optional[GetProgressionsRequestType]
            Filter by progression type

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedProgressions
            Paginated list of progressions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progressions.list_all_progressions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_all_progressions(
            page=page, page_size=page_size, type=type, request_options=request_options
        )
        return _response.data

    async def create_a_progression(
        self,
        *,
        name: str,
        type: CreateProgressionRequestType,
        parameters: typing.Dict[str, typing.Any],
        admin: typing.Optional[PostProgressionsRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Progression:
        """
        Create a new progression (admin only)

        Parameters
        ----------
        name : str

        type : CreateProgressionRequestType

        parameters : typing.Dict[str, typing.Any]

        admin : typing.Optional[PostProgressionsRequestXAdmin]
            Set to "true" for admin privileges

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Progression
            Progression created

        Examples
        --------
        import asyncio

        from fern.progressions import CreateProgressionRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progressions.create_a_progression(
                name="name",
                type=CreateProgressionRequestType.LINEAR,
                parameters={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_progression(
            name=name, type=type, parameters=parameters, admin=admin, request_options=request_options
        )
        return _response.data

    async def get_a_progression_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Progression:
        """
        Parameters
        ----------
        id : str
            Progression ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Progression
            Progression found

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progressions.get_a_progression_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_progression_by_id(id, request_options=request_options)
        return _response.data

    async def update_a_progression(
        self,
        id: str,
        *,
        admin: typing.Optional[PutProgressionsIdRequestXAdmin] = None,
        name: typing.Optional[str] = OMIT,
        type: typing.Optional[UpdateProgressionRequestType] = OMIT,
        parameters: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Progression:
        """
        Update a progression (admin only)

        Parameters
        ----------
        id : str
            Progression ID

        admin : typing.Optional[PutProgressionsIdRequestXAdmin]
            Set to "true" for admin privileges

        name : typing.Optional[str]

        type : typing.Optional[UpdateProgressionRequestType]

        parameters : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Progression
            Progression updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            user_id="YOUR_USER_ID",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.progressions.update_a_progression(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_a_progression(
            id, admin=admin, name=name, type=type, parameters=parameters, request_options=request_options
        )
        return _response.data

    async def delete_a_progression(
        self,
        id: str,
        *,
        admin: typing.Optional[DeleteProgressionsIdRequestXAdmin] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete a progression (admin only)

        Parameters
        ----------
        id : str
            Progression ID

        admin : typing.Optional[DeleteProgressionsIdRequestXAdmin]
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
            await client.progressions.delete_a_progression(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_a_progression(id, admin=admin, request_options=request_options)
        return _response.data
