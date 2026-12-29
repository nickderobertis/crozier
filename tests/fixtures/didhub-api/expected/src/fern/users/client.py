

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.paginated_users_response import PaginatedUsersResponse
from ..types.user import User
from .raw_client import AsyncRawUsersClient, RawUsersClient
from .types.get_users_request_sort_order import GetUsersRequestSortOrder


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def get_users(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        is_admin: typing.Optional[bool] = None,
        is_system: typing.Optional[bool] = None,
        is_approved: typing.Optional[bool] = None,
        sort_by: typing.Optional[str] = None,
        sort_order: typing.Optional[GetUsersRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedUsersResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        username : typing.Optional[str]

        is_admin : typing.Optional[bool]

        is_system : typing.Optional[bool]

        is_approved : typing.Optional[bool]

        sort_by : typing.Optional[str]

        sort_order : typing.Optional[GetUsersRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedUsersResponse
            Paginated list of users

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.get_users()
        """
        _response = self._raw_client.get_users(
            page=page,
            per_page=per_page,
            search=search,
            username=username,
            is_admin=is_admin,
            is_system=is_system,
            is_approved=is_approved,
            sort_by=sort_by,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    def create_user(
        self,
        *,
        username: str,
        password_hash: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Parameters
        ----------
        username : str

        password_hash : str
            SHA-256 hash of password (64 hex characters)

        display_name : typing.Optional[str]

        roles : typing.Optional[typing.Sequence[str]]
            Roles to assign (e.g., ["admin", "system", "user"]). Admin-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Created user

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.create_user(
            username="username",
            password_hash="passwordHash",
        )
        """
        _response = self._raw_client.create_user(
            username=username,
            password_hash=password_hash,
            display_name=display_name,
            roles=roles,
            request_options=request_options,
        )
        return _response.data

    def get_user_by_id(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.get_user_by_id(
            user_id="userId",
        )
        """
        _response = self._raw_client.get_user_by_id(user_id, request_options=request_options)
        return _response.data

    def delete_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.delete_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data

    def update_user(
        self,
        user_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Parameters
        ----------
        user_id : str

        display_name : typing.Optional[str]

        roles : typing.Optional[typing.Sequence[str]]
            Roles to assign (e.g., ["admin", "system", "user"]). Admin-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Updated user

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.update_user(
            user_id="userId",
        )
        """
        _response = self._raw_client.update_user(
            user_id, display_name=display_name, roles=roles, request_options=request_options
        )
        return _response.data

    def update_user_password(
        self,
        user_id: str,
        *,
        new_password_hash: str,
        current_password_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        user_id : str

        new_password_hash : str
            SHA-256 hash of new password (64 hex characters)

        current_password_hash : typing.Optional[str]
            SHA-256 hash of current password (64 hex characters)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.update_user_password(
            user_id="userId",
            new_password_hash="newPasswordHash",
        )
        """
        _response = self._raw_client.update_user_password(
            user_id,
            new_password_hash=new_password_hash,
            current_password_hash=current_password_hash,
            request_options=request_options,
        )
        return _response.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def get_users(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        search: typing.Optional[str] = None,
        username: typing.Optional[str] = None,
        is_admin: typing.Optional[bool] = None,
        is_system: typing.Optional[bool] = None,
        is_approved: typing.Optional[bool] = None,
        sort_by: typing.Optional[str] = None,
        sort_order: typing.Optional[GetUsersRequestSortOrder] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PaginatedUsersResponse:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        search : typing.Optional[str]

        username : typing.Optional[str]

        is_admin : typing.Optional[bool]

        is_system : typing.Optional[bool]

        is_approved : typing.Optional[bool]

        sort_by : typing.Optional[str]

        sort_order : typing.Optional[GetUsersRequestSortOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaginatedUsersResponse
            Paginated list of users

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_users(
            page=page,
            per_page=per_page,
            search=search,
            username=username,
            is_admin=is_admin,
            is_system=is_system,
            is_approved=is_approved,
            sort_by=sort_by,
            sort_order=sort_order,
            request_options=request_options,
        )
        return _response.data

    async def create_user(
        self,
        *,
        username: str,
        password_hash: str,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Parameters
        ----------
        username : str

        password_hash : str
            SHA-256 hash of password (64 hex characters)

        display_name : typing.Optional[str]

        roles : typing.Optional[typing.Sequence[str]]
            Roles to assign (e.g., ["admin", "system", "user"]). Admin-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Created user

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.create_user(
                username="username",
                password_hash="passwordHash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user(
            username=username,
            password_hash=password_hash,
            display_name=display_name,
            roles=roles,
            request_options=request_options,
        )
        return _response.data

    async def get_user_by_id(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> User:
        """
        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            User details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_user_by_id(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_by_id(user_id, request_options=request_options)
        return _response.data

    async def delete_user(self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        user_id : str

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.delete_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data

    async def update_user(
        self,
        user_id: str,
        *,
        display_name: typing.Optional[str] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> User:
        """
        Parameters
        ----------
        user_id : str

        display_name : typing.Optional[str]

        roles : typing.Optional[typing.Sequence[str]]
            Roles to assign (e.g., ["admin", "system", "user"]). Admin-only.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        User
            Updated user

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.update_user(
                user_id="userId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(
            user_id, display_name=display_name, roles=roles, request_options=request_options
        )
        return _response.data

    async def update_user_password(
        self,
        user_id: str,
        *,
        new_password_hash: str,
        current_password_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        user_id : str

        new_password_hash : str
            SHA-256 hash of new password (64 hex characters)

        current_password_hash : typing.Optional[str]
            SHA-256 hash of current password (64 hex characters)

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.update_user_password(
                user_id="userId",
                new_password_hash="newPasswordHash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_password(
            user_id,
            new_password_hash=new_password_hash,
            current_password_hash=current_password_hash,
            request_options=request_options,
        )
        return _response.data
