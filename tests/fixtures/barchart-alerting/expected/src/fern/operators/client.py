

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.operator import Operator
from .raw_client import AsyncRawOperatorsClient, RawOperatorsClient


class OperatorsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOperatorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOperatorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOperatorsClient
        """
        return self._raw_client

    def retrieve_operators(self, *, request_options: typing.Optional[RequestOptions] = None) -> Operator:
        """
        Retrieves a list of operators (for use in conjunction with properties).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operator
            A JSON document containing an array of operators, conforming to the operator schema.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.operators.retrieve_operators()
        """
        _response = self._raw_client.retrieve_operators(request_options=request_options)
        return _response.data


class AsyncOperatorsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOperatorsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOperatorsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOperatorsClient
        """
        return self._raw_client

    async def retrieve_operators(self, *, request_options: typing.Optional[RequestOptions] = None) -> Operator:
        """
        Retrieves a list of operators (for use in conjunction with properties).

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Operator
            A JSON document containing an array of operators, conforming to the operator schema.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.operators.retrieve_operators()


        asyncio.run(main())
        """
        _response = await self._raw_client.retrieve_operators(request_options=request_options)
        return _response.data
