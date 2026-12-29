

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.first_name_str import FirstNameStr
from ..types.last_name_str import LastNameStr
from ..types.profile import Profile
from ..types.supported_locale import SupportedLocale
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

    def get_my_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> Profile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.get_my_profile()
        """
        _response = self._raw_client.get_my_profile(request_options=request_options)
        return _response.data

    def update_my_profile(
        self,
        *,
        first_name: typing.Optional[FirstNameStr] = OMIT,
        last_name: typing.Optional[LastNameStr] = OMIT,
        language: typing.Optional[SupportedLocale] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Profile:
        """
        Parameters
        ----------
        first_name : typing.Optional[FirstNameStr]

        last_name : typing.Optional[LastNameStr]

        language : typing.Optional[SupportedLocale]
            Persisted UI/communications language. None means no persisted choice.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.update_my_profile()
        """
        _response = self._raw_client.update_my_profile(
            first_name=first_name, last_name=last_name, language=language, request_options=request_options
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

    async def get_my_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> Profile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.get_my_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_profile(request_options=request_options)
        return _response.data

    async def update_my_profile(
        self,
        *,
        first_name: typing.Optional[FirstNameStr] = OMIT,
        last_name: typing.Optional[LastNameStr] = OMIT,
        language: typing.Optional[SupportedLocale] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Profile:
        """
        Parameters
        ----------
        first_name : typing.Optional[FirstNameStr]

        last_name : typing.Optional[LastNameStr]

        language : typing.Optional[SupportedLocale]
            Persisted UI/communications language. None means no persisted choice.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Profile
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.update_my_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_my_profile(
            first_name=first_name, last_name=last_name, language=language, request_options=request_options
        )
        return _response.data
