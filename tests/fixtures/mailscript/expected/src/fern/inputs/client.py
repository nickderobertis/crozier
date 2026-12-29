

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_all_inputs_response import GetAllInputsResponse
from .raw_client import AsyncRawInputsClient, RawInputsClient


class InputsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInputsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInputsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInputsClient
        """
        return self._raw_client

    def get_all_inputs(
        self, *, name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllInputsResponse:
        """


        Parameters
        ----------
        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllInputsResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.inputs.get_all_inputs()
        """
        _response = self._raw_client.get_all_inputs(name=name, request_options=request_options)
        return _response.data


class AsyncInputsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInputsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInputsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInputsClient
        """
        return self._raw_client

    async def get_all_inputs(
        self, *, name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllInputsResponse:
        """


        Parameters
        ----------
        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllInputsResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.inputs.get_all_inputs()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_inputs(name=name, request_options=request_options)
        return _response.data
