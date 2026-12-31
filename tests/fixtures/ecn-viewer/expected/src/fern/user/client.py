

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.login_request import LoginRequest
from ..types.login_success_response import LoginSuccessResponse
from ..types.refresh_request import RefreshRequest
from ..types.refresh_success_response import RefreshSuccessResponse
from ..types.user_profile_details_response import UserProfileDetailsResponse
from .raw_client import AsyncRawUserClient, RawUserClient


OMIT = typing.cast(typing.Any, ...)


class UserClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserClient
        """
        return self._raw_client

    def login(
        self, *, request: LoginRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> LoginSuccessResponse:
        """
        Parameters
        ----------
        request : LoginRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginSuccessResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user.login(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.login(request=request, request_options=request_options)
        return _response.data

    def refresh(
        self, *, request: RefreshRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> RefreshSuccessResponse:
        """
        Parameters
        ----------
        request : RefreshRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RefreshSuccessResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user.refresh(
            request="string",
        )
        """
        _response = self._raw_client.refresh(request=request, request_options=request_options)
        return _response.data

    def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.user.logout()
        """
        _response = self._raw_client.logout(request_options=request_options)
        return _response.data

    def get_user_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserProfileDetailsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfileDetailsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user.get_user_profile()
        """
        _response = self._raw_client.get_user_profile(request_options=request_options)
        return _response.data


class AsyncUserClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserClient
        """
        return self._raw_client

    async def login(
        self, *, request: LoginRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> LoginSuccessResponse:
        """
        Parameters
        ----------
        request : LoginRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LoginSuccessResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user.login(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.login(request=request, request_options=request_options)
        return _response.data

    async def refresh(
        self, *, request: RefreshRequest, request_options: typing.Optional[RequestOptions] = None
    ) -> RefreshSuccessResponse:
        """
        Parameters
        ----------
        request : RefreshRequest

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RefreshSuccessResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user.refresh(
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.refresh(request=request, request_options=request_options)
        return _response.data

    async def logout(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.user.logout()


        asyncio.run(main())
        """
        _response = await self._raw_client.logout(request_options=request_options)
        return _response.data

    async def get_user_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserProfileDetailsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserProfileDetailsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user.get_user_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_profile(request_options=request_options)
        return _response.data
