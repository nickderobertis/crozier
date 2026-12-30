

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.page_user_response import PageUserResponse
from ..types.user_response import UserResponse
from .raw_client import AsyncRawUsersClient, RawUsersClient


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

    def list_users(
        self,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageUserResponse:
        """
        Retrieve a paginated list of all users in the system.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageUserResponse
            Successfully retrieved user list

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.list_users()
        """
        _response = self._raw_client.list_users(page=page, size=size, request_options=request_options)
        return _response.data

    def register_user(
        self,
        *,
        email: str,
        full_name: str,
        password: str,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserResponse:
        """
        Register a new user account via Supabase Auth. Public endpoint - no authentication required.

        Parameters
        ----------
        email : str
            User email address

        full_name : str
            User full name (letters, spaces, hyphens, dots, apostrophes only)

        password : str
            User password (minimum 8 characters, must contain uppercase, lowercase, digit, and special character)

        is_active : typing.Optional[bool]
            Whether user account is active

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User registered successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.register_user(
            email="user@example.com",
            full_name="John Doe",
            password="password",
        )
        """
        _response = self._raw_client.register_user(
            email=email, full_name=full_name, password=password, is_active=is_active, request_options=request_options
        )
        return _response.data

    def get_user_by_id(self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponse:
        """
        Retrieve detailed information about a specific user.

        Parameters
        ----------
        user_id : int
            Unique identifier for the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Successfully retrieved user

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.get_user_by_id(
            user_id=1,
        )
        """
        _response = self._raw_client.get_user_by_id(user_id, request_options=request_options)
        return _response.data

    def delete_user(self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Permanently delete a user account and all associated data using Supabase Admin API.

        Parameters
        ----------
        user_id : int
            Unique identifier for the user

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.delete_user(
            user_id=1,
        )
        """
        _response = self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data

    def update_user(
        self,
        user_id: int,
        *,
        full_name: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserResponse:
        """
        Update user profile information and settings.

        Parameters
        ----------
        user_id : int
            Unique identifier for the user

        full_name : typing.Optional[str]
            Updated user full name

        is_active : typing.Optional[bool]
            Updated user active status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.update_user(
            user_id=1,
        )
        """
        _response = self._raw_client.update_user(
            user_id, full_name=full_name, is_active=is_active, request_options=request_options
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

    async def list_users(
        self,
        *,
        page: typing.Optional[int] = None,
        size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageUserResponse:
        """
        Retrieve a paginated list of all users in the system.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number

        size : typing.Optional[int]
            Page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageUserResponse
            Successfully retrieved user list

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.list_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_users(page=page, size=size, request_options=request_options)
        return _response.data

    async def register_user(
        self,
        *,
        email: str,
        full_name: str,
        password: str,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserResponse:
        """
        Register a new user account via Supabase Auth. Public endpoint - no authentication required.

        Parameters
        ----------
        email : str
            User email address

        full_name : str
            User full name (letters, spaces, hyphens, dots, apostrophes only)

        password : str
            User password (minimum 8 characters, must contain uppercase, lowercase, digit, and special character)

        is_active : typing.Optional[bool]
            Whether user account is active

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User registered successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.register_user(
                email="user@example.com",
                full_name="John Doe",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.register_user(
            email=email, full_name=full_name, password=password, is_active=is_active, request_options=request_options
        )
        return _response.data

    async def get_user_by_id(
        self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserResponse:
        """
        Retrieve detailed information about a specific user.

        Parameters
        ----------
        user_id : int
            Unique identifier for the user

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            Successfully retrieved user

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.get_user_by_id(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_by_id(user_id, request_options=request_options)
        return _response.data

    async def delete_user(self, user_id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Permanently delete a user account and all associated data using Supabase Admin API.

        Parameters
        ----------
        user_id : int
            Unique identifier for the user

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.delete_user(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data

    async def update_user(
        self,
        user_id: int,
        *,
        full_name: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserResponse:
        """
        Update user profile information and settings.

        Parameters
        ----------
        user_id : int
            Unique identifier for the user

        full_name : typing.Optional[str]
            Updated user full name

        is_active : typing.Optional[bool]
            Updated user active status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponse
            User updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.update_user(
                user_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user(
            user_id, full_name=full_name, is_active=is_active, request_options=request_options
        )
        return _response.data
