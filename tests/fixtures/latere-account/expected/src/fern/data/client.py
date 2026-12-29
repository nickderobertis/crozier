

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.data_places import DataPlaces
from ..types.model_data_terms import ModelDataTerms
from .raw_client import AsyncRawDataClient, RawDataClient


class DataClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawDataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawDataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawDataClient
        """
        return self._raw_client

    def read_data_places(self, *, request_options: typing.Optional[RequestOptions] = None) -> DataPlaces:
        """
        Where the installation keeps sessions and where it runs a session's machine, as its operator states them. Each is a country code and a place. A place the operator has not stated is left out, and a client then says it is not stated rather than deriving one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataPlaces
            The places the operator has stated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.data.read_data_places()
        """
        _response = self._raw_client.read_data_places(request_options=request_options)
        return _response.data

    def read_model_data_terms(
        self,
        *,
        name: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelDataTerms:
        """
        The data terms of the models the request names, and the name a person reads for each and its price: whether a request to the model can be kept by a provider that serves it, and the providers that serve it with the countries each states. Name each model once with a `name` parameter, as a session's log names the model that ran a turn. The answer holds one entry per name, in the order asked, and no model the request did not name. A name the catalog does not hold is answered with the name alone, and a model whose terms have not been read yet with its names alone. A model served by several providers does not say which one answered a given request, and the terms are the ones listed today, not those of the day a turn ran.

        Parameters
        ----------
        name : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A model's name, `<vendor>/<model>`. Repeat the parameter for each model, at most 20.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelDataTerms
            The data terms of each model named.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.data.read_model_data_terms()
        """
        _response = self._raw_client.read_model_data_terms(name=name, request_options=request_options)
        return _response.data


class AsyncDataClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawDataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawDataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawDataClient
        """
        return self._raw_client

    async def read_data_places(self, *, request_options: typing.Optional[RequestOptions] = None) -> DataPlaces:
        """
        Where the installation keeps sessions and where it runs a session's machine, as its operator states them. Each is a country code and a place. A place the operator has not stated is left out, and a client then says it is not stated rather than deriving one.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DataPlaces
            The places the operator has stated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data.read_data_places()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_data_places(request_options=request_options)
        return _response.data

    async def read_model_data_terms(
        self,
        *,
        name: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ModelDataTerms:
        """
        The data terms of the models the request names, and the name a person reads for each and its price: whether a request to the model can be kept by a provider that serves it, and the providers that serve it with the countries each states. Name each model once with a `name` parameter, as a session's log names the model that ran a turn. The answer holds one entry per name, in the order asked, and no model the request did not name. A name the catalog does not hold is answered with the name alone, and a model whose terms have not been read yet with its names alone. A model served by several providers does not say which one answered a given request, and the terms are the ones listed today, not those of the day a turn ran.

        Parameters
        ----------
        name : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            A model's name, `<vendor>/<model>`. Repeat the parameter for each model, at most 20.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ModelDataTerms
            The data terms of each model named.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.data.read_model_data_terms()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_model_data_terms(name=name, request_options=request_options)
        return _response.data
