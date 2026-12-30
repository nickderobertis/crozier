

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tak_user import TakUser
from .raw_client import AsyncRawRegistrationApiClient, RawRegistrationApiClient


class RegistrationApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRegistrationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRegistrationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRegistrationApiClient
        """
        return self._raw_client

    def sign_up(
        self, *, email_address: str, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        email_address : str

        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.registration_api.sign_up(
            email_address="emailAddress",
            token="token",
        )
        """
        _response = self._raw_client.sign_up(email_address=email_address, token=token, request_options=request_options)
        return _response.data

    def invite(
        self,
        *,
        email_address: str,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        email_address : str

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.registration_api.invite(
            email_address="emailAddress",
        )
        """
        _response = self._raw_client.invite(email_address=email_address, group=group, request_options=request_options)
        return _response.data

    def confirm(self, token: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.registration_api.confirm(
            token="token",
        )
        """
        _response = self._raw_client.confirm(token, request_options=request_options)
        return _response.data

    def get_all_users1(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TakUser]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TakUser]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.registration_api.get_all_users1()
        """
        _response = self._raw_client.get_all_users1(request_options=request_options)
        return _response.data


class AsyncRegistrationApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRegistrationApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRegistrationApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRegistrationApiClient
        """
        return self._raw_client

    async def sign_up(
        self, *, email_address: str, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        email_address : str

        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.registration_api.sign_up(
                email_address="emailAddress",
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sign_up(
            email_address=email_address, token=token, request_options=request_options
        )
        return _response.data

    async def invite(
        self,
        *,
        email_address: str,
        group: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        email_address : str

        group : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.registration_api.invite(
                email_address="emailAddress",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.invite(
            email_address=email_address, group=group, request_options=request_options
        )
        return _response.data

    async def confirm(self, token: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.registration_api.confirm(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.confirm(token, request_options=request_options)
        return _response.data

    async def get_all_users1(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[TakUser]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TakUser]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.registration_api.get_all_users1()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_users1(request_options=request_options)
        return _response.data
