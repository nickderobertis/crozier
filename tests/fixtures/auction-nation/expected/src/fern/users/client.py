

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.user_details_vm import UserDetailsVm
from ..types.users_vm import UsersVm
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

    def getusers(self, *, request_options: typing.Optional[RequestOptions] = None) -> UsersVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.getusers()
        """
        _response = self._raw_client.getusers(request_options=request_options)
        return _response.data

    def getuser(
        self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserDetailsVm:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserDetailsVm


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.getuser(
            id="id",
        )
        """
        _response = self._raw_client.getuser(id, request_options=request_options)
        return _response.data

    def putuser(
        self,
        id_: typing.Optional[str],
        *,
        id: typing.Optional[str] = OMIT,
        user_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        language_id: typing.Optional[int] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        time_zone_id: typing.Optional[int] = OMIT,
        display_setting_id: typing.Optional[int] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : typing.Optional[str]

        id : typing.Optional[str]

        user_name : typing.Optional[str]

        email : typing.Optional[str]

        language_id : typing.Optional[int]

        currency_id : typing.Optional[int]

        time_zone_id : typing.Optional[int]

        display_setting_id : typing.Optional[int]

        roles : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.putuser(
            id_="id",
        )
        """
        _response = self._raw_client.putuser(
            id_,
            id=id,
            user_name=user_name,
            email=email,
            language_id=language_id,
            currency_id=currency_id,
            time_zone_id=time_zone_id,
            display_setting_id=display_setting_id,
            roles=roles,
            request_options=request_options,
        )
        return _response.data

    def getuseridbyusername(
        self, user_name: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        user_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )
        client.users.getuseridbyusername(
            user_name="userName",
        )
        """
        _response = self._raw_client.getuseridbyusername(user_name, request_options=request_options)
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

    async def getusers(self, *, request_options: typing.Optional[RequestOptions] = None) -> UsersVm:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UsersVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.getusers()


        asyncio.run(main())
        """
        _response = await self._raw_client.getusers(request_options=request_options)
        return _response.data

    async def getuser(
        self, id: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserDetailsVm:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserDetailsVm


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.getuser(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getuser(id, request_options=request_options)
        return _response.data

    async def putuser(
        self,
        id_: typing.Optional[str],
        *,
        id: typing.Optional[str] = OMIT,
        user_name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        language_id: typing.Optional[int] = OMIT,
        currency_id: typing.Optional[int] = OMIT,
        time_zone_id: typing.Optional[int] = OMIT,
        display_setting_id: typing.Optional[int] = OMIT,
        roles: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_ : typing.Optional[str]

        id : typing.Optional[str]

        user_name : typing.Optional[str]

        email : typing.Optional[str]

        language_id : typing.Optional[int]

        currency_id : typing.Optional[int]

        time_zone_id : typing.Optional[int]

        display_setting_id : typing.Optional[int]

        roles : typing.Optional[typing.Sequence[str]]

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
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.putuser(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.putuser(
            id_,
            id=id,
            user_name=user_name,
            email=email,
            language_id=language_id,
            currency_id=currency_id,
            time_zone_id=time_zone_id,
            display_setting_id=display_setting_id,
            roles=roles,
            request_options=request_options,
        )
        return _response.data

    async def getuseridbyusername(
        self, user_name: typing.Optional[str], *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        user_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.users.getuseridbyusername(
                user_name="userName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getuseridbyusername(user_name, request_options=request_options)
        return _response.data
