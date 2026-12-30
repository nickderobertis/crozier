

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_collection_injector_config import ApiResponseCollectionInjectorConfig
from ..types.api_response_set_injector_config import ApiResponseSetInjectorConfig
from .raw_client import AsyncRawInjectionApiClient, RawInjectionApiClient


OMIT = typing.cast(typing.Any, ...)


class InjectionApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawInjectionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawInjectionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawInjectionApiClient
        """
        return self._raw_client

    def get_all_cot_injectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetInjectorConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetInjectorConfig
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.injection_api.get_all_cot_injectors()
        """
        _response = self._raw_client.get_all_cot_injectors(request_options=request_options)
        return _response.data

    def put_cot_injector(
        self,
        *,
        uid: typing.Optional[str] = OMIT,
        to_inject: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetInjectorConfig:
        """
        Parameters
        ----------
        uid : typing.Optional[str]

        to_inject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetInjectorConfig
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.injection_api.put_cot_injector()
        """
        _response = self._raw_client.put_cot_injector(uid=uid, to_inject=to_inject, request_options=request_options)
        return _response.data

    def delete_injector(
        self, *, uid: str, to_inject: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetInjectorConfig:
        """
        Parameters
        ----------
        uid : str

        to_inject : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetInjectorConfig
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.injection_api.delete_injector(
            uid="uid",
            to_inject="toInject",
        )
        """
        _response = self._raw_client.delete_injector(uid=uid, to_inject=to_inject, request_options=request_options)
        return _response.data

    def get_one_cot_injector(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionInjectorConfig:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionInjectorConfig
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.injection_api.get_one_cot_injector(
            uid="uid",
        )
        """
        _response = self._raw_client.get_one_cot_injector(uid, request_options=request_options)
        return _response.data


class AsyncInjectionApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawInjectionApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawInjectionApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawInjectionApiClient
        """
        return self._raw_client

    async def get_all_cot_injectors(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetInjectorConfig:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetInjectorConfig
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.injection_api.get_all_cot_injectors()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_cot_injectors(request_options=request_options)
        return _response.data

    async def put_cot_injector(
        self,
        *,
        uid: typing.Optional[str] = OMIT,
        to_inject: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseSetInjectorConfig:
        """
        Parameters
        ----------
        uid : typing.Optional[str]

        to_inject : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetInjectorConfig
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.injection_api.put_cot_injector()


        asyncio.run(main())
        """
        _response = await self._raw_client.put_cot_injector(
            uid=uid, to_inject=to_inject, request_options=request_options
        )
        return _response.data

    async def delete_injector(
        self, *, uid: str, to_inject: str, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseSetInjectorConfig:
        """
        Parameters
        ----------
        uid : str

        to_inject : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseSetInjectorConfig
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.injection_api.delete_injector(
                uid="uid",
                to_inject="toInject",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_injector(
            uid=uid, to_inject=to_inject, request_options=request_options
        )
        return _response.data

    async def get_one_cot_injector(
        self, uid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiResponseCollectionInjectorConfig:
        """
        Parameters
        ----------
        uid : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionInjectorConfig
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.injection_api.get_one_cot_injector(
                uid="uid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_one_cot_injector(uid, request_options=request_options)
        return _response.data
