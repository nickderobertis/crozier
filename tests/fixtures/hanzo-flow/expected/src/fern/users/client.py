

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user_read import UserRead
from ..types.users_response import UsersResponse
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

    def read_all_users(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsersResponse:
        """
        Retrieve a list of users from the database with pagination.

        Parameters
        ----------
        skip : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.read_all_users()
        """
        _response = self._raw_client.read_all_users(skip=skip, limit=limit, request_options=request_options)
        return _response.data

    def add_user(
        self,
        *,
        username: str,
        password: str,
        optins: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRead:
        """
        Add a new user to the database.

        Parameters
        ----------
        username : str

        password : str

        optins : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.add_user(
            username="username",
            password="password",
        )
        """
        _response = self._raw_client.add_user(
            username=username, password=password, optins=optins, request_options=request_options
        )
        return _response.data

    def read_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserRead:
        """
        Retrieve the current user's data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.read_current_user()
        """
        _response = self._raw_client.read_current_user(request_options=request_options)
        return _response.data

    def delete_user(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a user from the database.

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.delete_user(
            user_id="user_id",
        )
        """
        _response = self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data

    def patch_user(
        self,
        user_id: str,
        *,
        username: typing.Optional[str] = OMIT,
        profile_image: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        is_superuser: typing.Optional[bool] = OMIT,
        last_login_at: typing.Optional[dt.datetime] = OMIT,
        optins: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRead:
        """
        Update an existing user's data.

        Parameters
        ----------
        user_id : str

        username : typing.Optional[str]

        profile_image : typing.Optional[str]

        password : typing.Optional[str]

        is_active : typing.Optional[bool]

        is_superuser : typing.Optional[bool]

        last_login_at : typing.Optional[dt.datetime]

        optins : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.patch_user(
            user_id="user_id",
        )
        """
        _response = self._raw_client.patch_user(
            user_id,
            username=username,
            profile_image=profile_image,
            password=password,
            is_active=is_active,
            is_superuser=is_superuser,
            last_login_at=last_login_at,
            optins=optins,
            request_options=request_options,
        )
        return _response.data

    def reset_password(
        self,
        user_id: str,
        *,
        username: typing.Optional[str] = OMIT,
        profile_image: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        is_superuser: typing.Optional[bool] = OMIT,
        last_login_at: typing.Optional[dt.datetime] = OMIT,
        optins: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRead:
        """
        Reset a user's password.

        Parameters
        ----------
        user_id : str

        username : typing.Optional[str]

        profile_image : typing.Optional[str]

        password : typing.Optional[str]

        is_active : typing.Optional[bool]

        is_superuser : typing.Optional[bool]

        last_login_at : typing.Optional[dt.datetime]

        optins : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.reset_password(
            user_id="user_id",
        )
        """
        _response = self._raw_client.reset_password(
            user_id,
            username=username,
            profile_image=profile_image,
            password=password,
            is_active=is_active,
            is_superuser=is_superuser,
            last_login_at=last_login_at,
            optins=optins,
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

    async def read_all_users(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UsersResponse:
        """
        Retrieve a list of users from the database with pagination.

        Parameters
        ----------
        skip : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.read_all_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_all_users(skip=skip, limit=limit, request_options=request_options)
        return _response.data

    async def add_user(
        self,
        *,
        username: str,
        password: str,
        optins: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRead:
        """
        Add a new user to the database.

        Parameters
        ----------
        username : str

        password : str

        optins : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.add_user(
                username="username",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_user(
            username=username, password=password, optins=optins, request_options=request_options
        )
        return _response.data

    async def read_current_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserRead:
        """
        Retrieve the current user's data.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.read_current_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_current_user(request_options=request_options)
        return _response.data

    async def delete_user(
        self, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Delete a user from the database.

        Parameters
        ----------
        user_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.delete_user(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user(user_id, request_options=request_options)
        return _response.data

    async def patch_user(
        self,
        user_id: str,
        *,
        username: typing.Optional[str] = OMIT,
        profile_image: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        is_superuser: typing.Optional[bool] = OMIT,
        last_login_at: typing.Optional[dt.datetime] = OMIT,
        optins: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRead:
        """
        Update an existing user's data.

        Parameters
        ----------
        user_id : str

        username : typing.Optional[str]

        profile_image : typing.Optional[str]

        password : typing.Optional[str]

        is_active : typing.Optional[bool]

        is_superuser : typing.Optional[bool]

        last_login_at : typing.Optional[dt.datetime]

        optins : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.patch_user(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_user(
            user_id,
            username=username,
            profile_image=profile_image,
            password=password,
            is_active=is_active,
            is_superuser=is_superuser,
            last_login_at=last_login_at,
            optins=optins,
            request_options=request_options,
        )
        return _response.data

    async def reset_password(
        self,
        user_id: str,
        *,
        username: typing.Optional[str] = OMIT,
        profile_image: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        is_superuser: typing.Optional[bool] = OMIT,
        last_login_at: typing.Optional[dt.datetime] = OMIT,
        optins: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserRead:
        """
        Reset a user's password.

        Parameters
        ----------
        user_id : str

        username : typing.Optional[str]

        profile_image : typing.Optional[str]

        password : typing.Optional[str]

        is_active : typing.Optional[bool]

        is_superuser : typing.Optional[bool]

        last_login_at : typing.Optional[dt.datetime]

        optins : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.reset_password(
                user_id="user_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reset_password(
            user_id,
            username=username,
            profile_image=profile_image,
            password=password,
            is_active=is_active,
            is_superuser=is_superuser,
            last_login_at=last_login_at,
            optins=optins,
            request_options=request_options,
        )
        return _response.data
