

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAppsClient, RawAppsClient


OMIT = typing.cast(typing.Any, ...)


class AppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAppsClient
        """
        return self._raw_client

    def app_webhook(
        self,
        id_path_param: str,
        *,
        id: str,
        payload: typing.Any,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : str

        id : str

        payload : typing.Any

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
        client.apps.app_webhook(
            id_path_param="idPathParam",
            id="id",
            payload={"key": "value"},
        )
        """
        _response = self._raw_client.app_webhook(id_path_param, id=id, payload=payload, request_options=request_options)
        return _response.data

    def rename_app(
        self, id_path_param: str, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : str

        id : str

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
        client.apps.rename_app(
            id_path_param="01G65Z755AFWAKHE12NY0CQ9FH",
            id="evt_1",
        )
        """
        _response = self._raw_client.rename_app(id_path_param, id=id, request_options=request_options)
        return _response.data


class AsyncAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAppsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAppsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAppsClient
        """
        return self._raw_client

    async def app_webhook(
        self,
        id_path_param: str,
        *,
        id: str,
        payload: typing.Any,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : str

        id : str

        payload : typing.Any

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
            await client.apps.app_webhook(
                id_path_param="idPathParam",
                id="id",
                payload={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.app_webhook(
            id_path_param, id=id, payload=payload, request_options=request_options
        )
        return _response.data

    async def rename_app(
        self, id_path_param: str, *, id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id_path_param : str

        id : str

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
            await client.apps.rename_app(
                id_path_param="01G65Z755AFWAKHE12NY0CQ9FH",
                id="evt_1",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rename_app(id_path_param, id=id, request_options=request_options)
        return _response.data
