

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_string import ApiResponseString
from .raw_client import AsyncRawPluginDataApiClient, RawPluginDataApiClient


OMIT = typing.cast(typing.Any, ...)


class PluginDataApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPluginDataApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPluginDataApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPluginDataApiClient
        """
        return self._raw_client

    def request_from_plugin(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_data_api.request_from_plugin(
            name="name",
            all_request_params={"allRequestParams": "allRequestParams"},
        )
        """
        _response = self._raw_client.request_from_plugin(
            name, all_request_params=all_request_params, request_options=request_options
        )
        return _response.data

    def update_in_plugin(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_data_api.update_in_plugin(
            name="name",
            all_request_params={"allRequestParams": "allRequestParams"},
            request="string",
        )
        """
        _response = self._raw_client.update_in_plugin(
            name, all_request_params=all_request_params, request=request, request_options=request_options
        )
        return _response.data

    def submit_to_plugin_utf8(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_data_api.submit_to_plugin_utf8(
            name="name",
            all_request_params={"allRequestParams": "allRequestParams"},
            request="string",
        )
        """
        _response = self._raw_client.submit_to_plugin_utf8(
            name, all_request_params=all_request_params, request=request, request_options=request_options
        )
        return _response.data

    def delete_from_plugin(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_data_api.delete_from_plugin(
            name="name",
            all_request_params={"allRequestParams": "allRequestParams"},
        )
        """
        _response = self._raw_client.delete_from_plugin(
            name, all_request_params=all_request_params, request_options=request_options
        )
        return _response.data

    def submit_to_plugin_utf8with_result(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.plugin_data_api.submit_to_plugin_utf8with_result(
            name="name",
            all_request_params={"allRequestParams": "allRequestParams"},
            request="string",
        )
        """
        _response = self._raw_client.submit_to_plugin_utf8with_result(
            name, all_request_params=all_request_params, request=request, request_options=request_options
        )
        return _response.data


class AsyncPluginDataApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPluginDataApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPluginDataApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPluginDataApiClient
        """
        return self._raw_client

    async def request_from_plugin(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_data_api.request_from_plugin(
                name="name",
                all_request_params={"allRequestParams": "allRequestParams"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.request_from_plugin(
            name, all_request_params=all_request_params, request_options=request_options
        )
        return _response.data

    async def update_in_plugin(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_data_api.update_in_plugin(
                name="name",
                all_request_params={"allRequestParams": "allRequestParams"},
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_in_plugin(
            name, all_request_params=all_request_params, request=request, request_options=request_options
        )
        return _response.data

    async def submit_to_plugin_utf8(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_data_api.submit_to_plugin_utf8(
                name="name",
                all_request_params={"allRequestParams": "allRequestParams"},
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_to_plugin_utf8(
            name, all_request_params=all_request_params, request=request, request_options=request_options
        )
        return _response.data

    async def delete_from_plugin(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseString:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_data_api.delete_from_plugin(
                name="name",
                all_request_params={"allRequestParams": "allRequestParams"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_from_plugin(
            name, all_request_params=all_request_params, request_options=request_options
        )
        return _response.data

    async def submit_to_plugin_utf8with_result(
        self,
        name: str,
        *,
        all_request_params: typing.Dict[str, str],
        request: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Parameters
        ----------
        name : str

        all_request_params : typing.Dict[str, str]

        request : str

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

        client = AsyncFernApi()


        async def main() -> None:
            await client.plugin_data_api.submit_to_plugin_utf8with_result(
                name="name",
                all_request_params={"allRequestParams": "allRequestParams"},
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.submit_to_plugin_utf8with_result(
            name, all_request_params=all_request_params, request=request, request_options=request_options
        )
        return _response.data
