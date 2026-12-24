

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawUsersClient, RawUsersClient
from .types.get_users_profile_response import GetUsersProfileResponse
from .types.get_users_usage_response import GetUsersUsageResponse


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

    def get_current_user_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetUsersProfileResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsersProfileResponse
            User profile data with statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.get_current_user_profile()
        """
        _response = self._raw_client.get_current_user_profile(request_options=request_options)
        return _response.data

    def update_user_profile(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        email : typing.Optional[str]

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
        client.users.update_user_profile()
        """
        _response = self._raw_client.update_user_profile(
            username=username, email=email, request_options=request_options
        )
        return _response.data

    def change_user_password(
        self, *, current_password: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        current_password : str

        new_password : str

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
        client.users.change_user_password(
            current_password="currentPassword",
            new_password="newPassword",
        )
        """
        _response = self._raw_client.change_user_password(
            current_password=current_password, new_password=new_password, request_options=request_options
        )
        return _response.data

    def get_current_users_usage_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetUsersUsageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsersUsageResponse
            Personal usage data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.users.get_current_users_usage_statistics()
        """
        _response = self._raw_client.get_current_users_usage_statistics(request_options=request_options)
        return _response.data

    def delete_user_account(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.users.delete_user_account()
        """
        _response = self._raw_client.delete_user_account(request_options=request_options)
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

    async def get_current_user_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetUsersProfileResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsersProfileResponse
            User profile data with statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_current_user_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_user_profile(request_options=request_options)
        return _response.data

    async def update_user_profile(
        self,
        *,
        username: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        username : typing.Optional[str]

        email : typing.Optional[str]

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
            await client.users.update_user_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_profile(
            username=username, email=email, request_options=request_options
        )
        return _response.data

    async def change_user_password(
        self, *, current_password: str, new_password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        current_password : str

        new_password : str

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
            await client.users.change_user_password(
                current_password="currentPassword",
                new_password="newPassword",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.change_user_password(
            current_password=current_password, new_password=new_password, request_options=request_options
        )
        return _response.data

    async def get_current_users_usage_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetUsersUsageResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsersUsageResponse
            Personal usage data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_current_users_usage_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_users_usage_statistics(request_options=request_options)
        return _response.data

    async def delete_user_account(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.users.delete_user_account()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_account(request_options=request_options)
        return _response.data
