

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_token import ApiToken
from .raw_client import AsyncRawApiTokenControllerClient, RawApiTokenControllerClient


OMIT = typing.cast(typing.Any, ...)


class ApiTokenControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiTokenControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiTokenControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiTokenControllerClient
        """
        return self._raw_client

    def api_tokens_create_api_token(
        self,
        *,
        name: str,
        organization_id: str,
        roles: typing.Sequence[typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiToken:
        """
        Parameters
        ----------
        name : str

        organization_id : str

        roles : typing.Sequence[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiToken
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_token_controller.api_tokens_create_api_token(
            name="name",
            organization_id="organizationId",
            roles=[],
        )
        """
        _response = self._raw_client.api_tokens_create_api_token(
            name=name, organization_id=organization_id, roles=roles, request_options=request_options
        )
        return _response.data

    def api_tokens_delete_api_token(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_token_controller.api_tokens_delete_api_token(
            id="id",
        )
        """
        _response = self._raw_client.api_tokens_delete_api_token(id, request_options=request_options)
        return _response.data


class AsyncApiTokenControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiTokenControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiTokenControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiTokenControllerClient
        """
        return self._raw_client

    async def api_tokens_create_api_token(
        self,
        *,
        name: str,
        organization_id: str,
        roles: typing.Sequence[typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiToken:
        """
        Parameters
        ----------
        name : str

        organization_id : str

        roles : typing.Sequence[typing.Any]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiToken
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_token_controller.api_tokens_create_api_token(
                name="name",
                organization_id="organizationId",
                roles=[],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.api_tokens_create_api_token(
            name=name, organization_id=organization_id, roles=roles, request_options=request_options
        )
        return _response.data

    async def api_tokens_delete_api_token(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_token_controller.api_tokens_delete_api_token(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.api_tokens_delete_api_token(id, request_options=request_options)
        return _response.data
