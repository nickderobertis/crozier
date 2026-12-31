

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.taxonomy import Taxonomy
from .raw_client import AsyncRawPayrollTaxonomiesClient, RawPayrollTaxonomiesClient


class PayrollTaxonomiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPayrollTaxonomiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPayrollTaxonomiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPayrollTaxonomiesClient
        """
        return self._raw_client

    def get_taxonomies(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        legal_entity_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Taxonomy]:
        """
        This endpoint allows you to retrieve taxonomies for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Taxonomies id array

        legal_entity_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Legal Entities id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Taxonomy]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_taxonomies.get_taxonomies()
        """
        _response = self._raw_client.get_taxonomies(
            ids=ids, legal_entity_ids=legal_entity_ids, request_options=request_options
        )
        return _response.data

    def get_a_taxonomy(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Taxonomy:
        """
        This endpoint allows you to retrieve a taxonomy by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Taxonomy
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.payroll_taxonomies.get_a_taxonomy(
            id=1,
        )
        """
        _response = self._raw_client.get_a_taxonomy(id, request_options=request_options)
        return _response.data


class AsyncPayrollTaxonomiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPayrollTaxonomiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPayrollTaxonomiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPayrollTaxonomiesClient
        """
        return self._raw_client

    async def get_taxonomies(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        legal_entity_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Taxonomy]:
        """
        This endpoint allows you to retrieve taxonomies for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Taxonomies id array

        legal_entity_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Legal Entities id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Taxonomy]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll_taxonomies.get_taxonomies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_taxonomies(
            ids=ids, legal_entity_ids=legal_entity_ids, request_options=request_options
        )
        return _response.data

    async def get_a_taxonomy(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Taxonomy:
        """
        This endpoint allows you to retrieve a taxonomy by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Taxonomy
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll_taxonomies.get_a_taxonomy(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_taxonomy(id, request_options=request_options)
        return _response.data
