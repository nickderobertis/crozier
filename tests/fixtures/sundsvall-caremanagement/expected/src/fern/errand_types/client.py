

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.errand_type_schema import ErrandTypeSchema
from .raw_client import AsyncRawErrandTypesClient, RawErrandTypesClient


class ErrandTypesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawErrandTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawErrandTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawErrandTypesClient
        """
        return self._raw_client

    def find_errand_types(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ErrandTypeSchema]:
        """
        Returns the descriptor for every registered errand type.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ErrandTypeSchema]
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_types.find_errand_types(
            municipality_id="municipalityId",
            namespace="namespace",
        )
        """
        _response = self._raw_client.find_errand_types(municipality_id, namespace, request_options=request_options)
        return _response.data

    def read_errand_type(
        self,
        municipality_id: str,
        namespace: str,
        type_slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ErrandTypeSchema:
        """
        Returns the descriptor for a single errand type slug, e.g. financial-assistance-renewal.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ErrandTypeSchema
            Successful Operation

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.errand_types.read_errand_type(
            municipality_id="municipalityId",
            namespace="namespace",
            type_slug="typeSlug",
        )
        """
        _response = self._raw_client.read_errand_type(
            municipality_id, namespace, type_slug, request_options=request_options
        )
        return _response.data


class AsyncErrandTypesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawErrandTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawErrandTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawErrandTypesClient
        """
        return self._raw_client

    async def find_errand_types(
        self, municipality_id: str, namespace: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ErrandTypeSchema]:
        """
        Returns the descriptor for every registered errand type.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ErrandTypeSchema]
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_types.find_errand_types(
                municipality_id="municipalityId",
                namespace="namespace",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.find_errand_types(
            municipality_id, namespace, request_options=request_options
        )
        return _response.data

    async def read_errand_type(
        self,
        municipality_id: str,
        namespace: str,
        type_slug: str,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ErrandTypeSchema:
        """
        Returns the descriptor for a single errand type slug, e.g. financial-assistance-renewal.

        Parameters
        ----------
        municipality_id : str

        namespace : str

        type_slug : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ErrandTypeSchema
            Successful Operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.errand_types.read_errand_type(
                municipality_id="municipalityId",
                namespace="namespace",
                type_slug="typeSlug",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_errand_type(
            municipality_id, namespace, type_slug, request_options=request_options
        )
        return _response.data
