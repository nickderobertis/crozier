

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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

    def create_user(
        self,
        *,
        email: str,
        password: str,
        company_id: typing.Optional[str] = OMIT,
        role_id: typing.Optional[str] = OMIT,
        resource_group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        email : str

        password : str

        company_id : typing.Optional[str]

        role_id : typing.Optional[str]

        resource_group_ids : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.user.create_user(
            email="email",
            password="password",
        )
        """
        _response = self._raw_client.create_user(
            email=email,
            password=password,
            company_id=company_id,
            role_id=role_id,
            resource_group_ids=resource_group_ids,
            request_options=request_options,
        )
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

    async def create_user(
        self,
        *,
        email: str,
        password: str,
        company_id: typing.Optional[str] = OMIT,
        role_id: typing.Optional[str] = OMIT,
        resource_group_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        email : str

        password : str

        company_id : typing.Optional[str]

        role_id : typing.Optional[str]

        resource_group_ids : typing.Optional[typing.Sequence[str]]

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.user.create_user(
                email="email",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user(
            email=email,
            password=password,
            company_id=company_id,
            role_id=role_id,
            resource_group_ids=resource_group_ids,
            request_options=request_options,
        )
        return _response.data
