

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.automation_response import AutomationResponse
from ..types.response_item import ResponseItem
from ..types.user_info import UserInfo
from .raw_client import AsyncRawUserManagementClient, RawUserManagementClient


OMIT = typing.cast(typing.Any, ...)


class UserManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserManagementClient
        """
        return self._raw_client

    def users_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[AutomationResponse]:
        """
        Information about all users.
        This is only possible for the admin user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AutomationResponse]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.user_management.users_get()
        """
        _response = self._raw_client.users_get(request_options=request_options)
        return _response.data

    def users_username_get(
        self, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserInfo:
        """
        Information about a user

        Parameters
        ----------
        user_name : str
            A user name used for authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserInfo
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.user_management.users_username_get(
            user_name="admin",
        )
        """
        _response = self._raw_client.users_username_get(user_name, request_options=request_options)
        return _response.data

    def users_username_password_put(
        self,
        user_name: str,
        *,
        new_password: str,
        old_password: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Change the password of the user.
        The default password of the `admin` user is equal to the `proof_of_possession`.
        For security reasons, the password should be changed after the first login.
        API keys created beforehand will still work, but the new password is required for future API key creation.

        Parameters
        ----------
        user_name : str
            A user name used for authentication.

        new_password : str
            The new password

        old_password : str
            The old password. Equal to the proof of possession by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.user_management.users_username_password_put(
            user_name="admin",
            new_password="new_password",
            old_password="proof_of_possession",
        )
        """
        _response = self._raw_client.users_username_password_put(
            user_name, new_password=new_password, old_password=old_password, request_options=request_options
        )
        return _response.data


class AsyncUserManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserManagementClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserManagementClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserManagementClient
        """
        return self._raw_client

    async def users_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AutomationResponse]:
        """
        Information about all users.
        This is only possible for the admin user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AutomationResponse]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.user_management.users_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.users_get(request_options=request_options)
        return _response.data

    async def users_username_get(
        self, user_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserInfo:
        """
        Information about a user

        Parameters
        ----------
        user_name : str
            A user name used for authentication.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserInfo
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.user_management.users_username_get(
                user_name="admin",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_username_get(user_name, request_options=request_options)
        return _response.data

    async def users_username_password_put(
        self,
        user_name: str,
        *,
        new_password: str,
        old_password: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseItem:
        """
        Change the password of the user.
        The default password of the `admin` user is equal to the `proof_of_possession`.
        For security reasons, the password should be changed after the first login.
        API keys created beforehand will still work, but the new password is required for future API key creation.

        Parameters
        ----------
        user_name : str
            A user name used for authentication.

        new_password : str
            The new password

        old_password : str
            The old password. Equal to the proof of possession by default.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseItem
            Accepted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.user_management.users_username_password_put(
                user_name="admin",
                new_password="new_password",
                old_password="proof_of_possession",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.users_username_password_put(
            user_name, new_password=new_password, old_password=old_password, request_options=request_options
        )
        return _response.data
