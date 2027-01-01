

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_credentials import ApiCredentials
from .raw_client import AsyncRawApiCredentialsClient, RawApiCredentialsClient


class ApiCredentialsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiCredentialsClient
        """
        return self._raw_client

    def get_credentials(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiCredentials:
        """
        Returns the existing API client credentials for the specified DFSP

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiCredentials
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_credentials.get_credentials(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.get_credentials(dfsp_id, request_options=request_options)
        return _response.data

    def create_credentials(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiCredentials:
        """
        Creates new API client credentials for the specified DFSP, replacing any existing ones

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiCredentials
            Credentials created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.api_credentials.create_credentials(
            dfsp_id="dfspId",
        )
        """
        _response = self._raw_client.create_credentials(dfsp_id, request_options=request_options)
        return _response.data


class AsyncApiCredentialsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiCredentialsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiCredentialsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiCredentialsClient
        """
        return self._raw_client

    async def get_credentials(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiCredentials:
        """
        Returns the existing API client credentials for the specified DFSP

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiCredentials
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_credentials.get_credentials(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_credentials(dfsp_id, request_options=request_options)
        return _response.data

    async def create_credentials(
        self, dfsp_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiCredentials:
        """
        Creates new API client credentials for the specified DFSP, replacing any existing ones

        Parameters
        ----------
        dfsp_id : str
            DFSP identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiCredentials
            Credentials created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_credentials.create_credentials(
                dfsp_id="dfspId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_credentials(dfsp_id, request_options=request_options)
        return _response.data
