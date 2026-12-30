

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ledger_info import LedgerInfo
from .raw_client import AsyncRawGeneralClient, RawGeneralClient


class GeneralClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGeneralClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGeneralClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGeneralClient
        """
        return self._raw_client

    def get_ledger_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> LedgerInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LedgerInfo
            Returns the latest ledger information.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.general.get_ledger_info()
        """
        _response = self._raw_client.get_ledger_info(request_options=request_options)
        return _response.data

    def get_spec_html(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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

        client = FernApi()
        client.general.get_spec_html()
        """
        _response = self._raw_client.get_spec_html(request_options=request_options)
        return _response.data

    def get_spec_yaml(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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

        client = FernApi()
        client.general.get_spec_yaml()
        """
        _response = self._raw_client.get_spec_yaml(request_options=request_options)
        return _response.data


class AsyncGeneralClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGeneralClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGeneralClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGeneralClient
        """
        return self._raw_client

    async def get_ledger_info(self, *, request_options: typing.Optional[RequestOptions] = None) -> LedgerInfo:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LedgerInfo
            Returns the latest ledger information.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.general.get_ledger_info()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_ledger_info(request_options=request_options)
        return _response.data

    async def get_spec_html(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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

        client = AsyncFernApi()


        async def main() -> None:
            await client.general.get_spec_html()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spec_html(request_options=request_options)
        return _response.data

    async def get_spec_yaml(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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

        client = AsyncFernApi()


        async def main() -> None:
            await client.general.get_spec_yaml()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_spec_yaml(request_options=request_options)
        return _response.data
