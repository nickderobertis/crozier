

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.glossary import Glossary
from ..types.nws_office_id import NwsOfficeId
from ..types.office_headline import OfficeHeadline
from ..types.office_headline_collection import OfficeHeadlineCollection
from ..types.text_product import TextProduct
from ..types.text_product_collection import TextProductCollection
from ..types.text_product_location_collection import TextProductLocationCollection
from ..types.text_product_type_collection import TextProductTypeCollection
from ..types.time import Time
from .raw_client import AsyncRawProductsClient, RawProductsClient


class ProductsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProductsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProductsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProductsClient
        """
        return self._raw_client

    def get_glossary_terms(self, *, request_options: typing.Optional[RequestOptions] = None) -> Glossary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Glossary
            A set of glossary terms

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_glossary_terms()
        """
        _response = self._raw_client.get_glossary_terms(request_options=request_options)
        return _response.data

    def get_office_headline(
        self, office_id: NwsOfficeId, headline_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OfficeHeadline:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        headline_id : str
            Headline record ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficeHeadline
            success

        Examples
        --------
        from fern import FernApi, NwsOfficeId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_office_headline(
            office_id=NwsOfficeId.ARH,
            headline_id="headlineId",
        )
        """
        _response = self._raw_client.get_office_headline(office_id, headline_id, request_options=request_options)
        return _response.data

    def get_office_headlines(
        self, office_id: NwsOfficeId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OfficeHeadlineCollection:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficeHeadlineCollection
            success

        Examples
        --------
        from fern import FernApi, NwsOfficeId

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_office_headlines(
            office_id=NwsOfficeId.ARH,
        )
        """
        _response = self._raw_client.get_office_headlines(office_id, request_options=request_options)
        return _response.data

    def get_products(
        self,
        *,
        location: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        office: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        wmoid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextProductCollection:
        """
        Parameters
        ----------
        location : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Location id

        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        office : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Issuing office

        wmoid : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            WMO id code

        type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Product code

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductCollection
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_products(
            start="0419",
            end="0419",
        )
        """
        _response = self._raw_client.get_products(
            location=location,
            start=start,
            end=end,
            office=office,
            wmoid=wmoid,
            type=type,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def get_product_locations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductLocationCollection:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductLocationCollection
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_product_locations()
        """
        _response = self._raw_client.get_product_locations(request_options=request_options)
        return _response.data

    def get_product_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductTypeCollection:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductTypeCollection
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_product_types()
        """
        _response = self._raw_client.get_product_types(request_options=request_options)
        return _response.data

    def get_product(self, product_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> TextProduct:
        """
        Parameters
        ----------
        product_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProduct
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_product(
            product_id="productId",
        )
        """
        _response = self._raw_client.get_product(product_id, request_options=request_options)
        return _response.data

    def get_products_by_type(
        self, type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductCollection:
        """
        Parameters
        ----------
        type_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductCollection
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_products_by_type(
            type_id="typeId",
        )
        """
        _response = self._raw_client.get_products_by_type(type_id, request_options=request_options)
        return _response.data

    def get_locations_by_product_type(
        self, type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductLocationCollection:
        """
        Parameters
        ----------
        type_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductLocationCollection
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_locations_by_product_type(
            type_id="typeId",
        )
        """
        _response = self._raw_client.get_locations_by_product_type(type_id, request_options=request_options)
        return _response.data

    def get_product_types_by_location(
        self, location_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductTypeCollection:
        """
        Parameters
        ----------
        location_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductTypeCollection
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_product_types_by_location(
            location_id="locationId",
        )
        """
        _response = self._raw_client.get_product_types_by_location(location_id, request_options=request_options)
        return _response.data

    def get_products_by_type_and_location(
        self, type_id: str, location_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductCollection:
        """
        Parameters
        ----------
        type_id : str
            .

        location_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductCollection
            success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.products.get_products_by_type_and_location(
            type_id="AFD",
            location_id="LOT",
        )
        """
        _response = self._raw_client.get_products_by_type_and_location(
            type_id, location_id, request_options=request_options
        )
        return _response.data


class AsyncProductsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProductsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProductsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProductsClient
        """
        return self._raw_client

    async def get_glossary_terms(self, *, request_options: typing.Optional[RequestOptions] = None) -> Glossary:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Glossary
            A set of glossary terms

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_glossary_terms()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_glossary_terms(request_options=request_options)
        return _response.data

    async def get_office_headline(
        self, office_id: NwsOfficeId, headline_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OfficeHeadline:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        headline_id : str
            Headline record ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficeHeadline
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsOfficeId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_office_headline(
                office_id=NwsOfficeId.ARH,
                headline_id="headlineId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_office_headline(office_id, headline_id, request_options=request_options)
        return _response.data

    async def get_office_headlines(
        self, office_id: NwsOfficeId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OfficeHeadlineCollection:
        """
        Parameters
        ----------
        office_id : NwsOfficeId
            NWS office ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OfficeHeadlineCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NwsOfficeId

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_office_headlines(
                office_id=NwsOfficeId.ARH,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_office_headlines(office_id, request_options=request_options)
        return _response.data

    async def get_products(
        self,
        *,
        location: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        start: typing.Optional[Time] = None,
        end: typing.Optional[Time] = None,
        office: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        wmoid: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        type: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TextProductCollection:
        """
        Parameters
        ----------
        location : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Location id

        start : typing.Optional[Time]
            Start time

        end : typing.Optional[Time]
            End time

        office : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Issuing office

        wmoid : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            WMO id code

        type : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Product code

        limit : typing.Optional[int]
            Limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_products(
                start="0419",
                end="0419",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_products(
            location=location,
            start=start,
            end=end,
            office=office,
            wmoid=wmoid,
            type=type,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def get_product_locations(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductLocationCollection:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductLocationCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_product_locations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product_locations(request_options=request_options)
        return _response.data

    async def get_product_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductTypeCollection:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductTypeCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_product_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product_types(request_options=request_options)
        return _response.data

    async def get_product(
        self, product_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProduct:
        """
        Parameters
        ----------
        product_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProduct
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_product(
                product_id="productId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product(product_id, request_options=request_options)
        return _response.data

    async def get_products_by_type(
        self, type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductCollection:
        """
        Parameters
        ----------
        type_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_products_by_type(
                type_id="typeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_products_by_type(type_id, request_options=request_options)
        return _response.data

    async def get_locations_by_product_type(
        self, type_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductLocationCollection:
        """
        Parameters
        ----------
        type_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductLocationCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_locations_by_product_type(
                type_id="typeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_locations_by_product_type(type_id, request_options=request_options)
        return _response.data

    async def get_product_types_by_location(
        self, location_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductTypeCollection:
        """
        Parameters
        ----------
        location_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductTypeCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_product_types_by_location(
                location_id="locationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product_types_by_location(location_id, request_options=request_options)
        return _response.data

    async def get_products_by_type_and_location(
        self, type_id: str, location_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TextProductCollection:
        """
        Parameters
        ----------
        type_id : str
            .

        location_id : str
            .

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TextProductCollection
            success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.products.get_products_by_type_and_location(
                type_id="AFD",
                location_id="LOT",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_products_by_type_and_location(
            type_id, location_id, request_options=request_options
        )
        return _response.data
