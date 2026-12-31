

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawDevelopClient, RawDevelopClient


class DevelopClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDevelopClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDevelopClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDevelopClient
        """
        return self._raw_client

    def swagger_ui_eltako_apidocs_api_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Provides the OpenAPI 3.1 specification of the API in YAML format.
        This file can be used to generate client libraries or server stubs.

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
            api_key="YOUR_API_KEY",
        )
        client.develop.swagger_ui_eltako_apidocs_api_get()
        """
        _response = self._raw_client.swagger_ui_eltako_apidocs_api_get(request_options=request_options)
        return _response.data

    def swagger_ui_eltako_apidocs_index_get(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Provides a Swagger UI based OpenAPI documentation with the ability to do live requests.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.develop.swagger_ui_eltako_apidocs_index_get()
        """
        _response = self._raw_client.swagger_ui_eltako_apidocs_index_get(request_options=request_options)
        return _response.data


class AsyncDevelopClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDevelopClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDevelopClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDevelopClient
        """
        return self._raw_client

    async def swagger_ui_eltako_apidocs_api_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Provides the OpenAPI 3.1 specification of the API in YAML format.
        This file can be used to generate client libraries or server stubs.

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.develop.swagger_ui_eltako_apidocs_api_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.swagger_ui_eltako_apidocs_api_get(request_options=request_options)
        return _response.data

    async def swagger_ui_eltako_apidocs_index_get(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Provides a Swagger UI based OpenAPI documentation with the ability to do live requests.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.develop.swagger_ui_eltako_apidocs_index_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.swagger_ui_eltako_apidocs_index_get(request_options=request_options)
        return _response.data
