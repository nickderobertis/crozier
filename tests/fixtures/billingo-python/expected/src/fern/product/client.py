

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.currency import Currency
from ..types.entitlement import Entitlement
from ..types.product import Product
from ..types.product_list import ProductList
from ..types.vat import Vat
from .raw_client import AsyncRawProductClient, RawProductClient


OMIT = typing.cast(typing.Any, ...)


class ProductClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProductClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProductClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProductClient
        """
        return self._raw_client

    def list_product(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProductList:
        """
        Returns a list of your products. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProductList
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.product.list_product()
        """
        _response = self._raw_client.list_product(
            page=page, per_page=per_page, query=query, request_options=request_options
        )
        return _response.data

    def create_product(
        self,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Create a new product. Returns a product object if the create is succeded.

        Parameters
        ----------
        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Product created successfully.

        Examples
        --------
        from fern import Currency, FernApi, Vat

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.product.create_product(
            name="name",
            currency=Currency.AED,
            vat=Vat.ZERO,
            unit="unit",
        )
        """
        _response = self._raw_client.create_product(
            name=name,
            currency=currency,
            vat=vat,
            unit=unit,
            id=id,
            comment=comment,
            net_unit_price=net_unit_price,
            general_ledger_number=general_ledger_number,
            general_ledger_taxcode=general_ledger_taxcode,
            entitlement=entitlement,
            request_options=request_options,
        )
        return _response.data

    def get_product(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Product:
        """
        Retrieves the details of an existing product.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Success response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.product.get_product(
            id=1,
        )
        """
        _response = self._raw_client.get_product(id, request_options=request_options)
        return _response.data

    def update_product(
        self,
        id_: int,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Update an existing product. Returns a product object if the update is succeded.

        Parameters
        ----------
        id_ : int

        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Product updated successfully.

        Examples
        --------
        from fern import Currency, FernApi, Vat

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.product.update_product(
            id_=1,
            name="name",
            currency=Currency.AED,
            vat=Vat.ZERO,
            unit="unit",
        )
        """
        _response = self._raw_client.update_product(
            id_,
            name=name,
            currency=currency,
            vat=vat,
            unit=unit,
            id=id,
            comment=comment,
            net_unit_price=net_unit_price,
            general_ledger_number=general_ledger_number,
            general_ledger_taxcode=general_ledger_taxcode,
            entitlement=entitlement,
            request_options=request_options,
        )
        return _response.data

    def delete_product(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing product.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.product.delete_product(
            id=1,
        )
        """
        _response = self._raw_client.delete_product(id, request_options=request_options)
        return _response.data


class AsyncProductClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProductClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProductClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProductClient
        """
        return self._raw_client

    async def list_product(
        self,
        *,
        page: typing.Optional[int] = None,
        per_page: typing.Optional[int] = None,
        query: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ProductList:
        """
        Returns a list of your products. The partners are returned sorted by creation date, with the most recent partners appearing first.

        Parameters
        ----------
        page : typing.Optional[int]

        per_page : typing.Optional[int]

        query : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProductList
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.product.list_product()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_product(
            page=page, per_page=per_page, query=query, request_options=request_options
        )
        return _response.data

    async def create_product(
        self,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Create a new product. Returns a product object if the create is succeded.

        Parameters
        ----------
        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Product created successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Currency, Vat

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.product.create_product(
                name="name",
                currency=Currency.AED,
                vat=Vat.ZERO,
                unit="unit",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_product(
            name=name,
            currency=currency,
            vat=vat,
            unit=unit,
            id=id,
            comment=comment,
            net_unit_price=net_unit_price,
            general_ledger_number=general_ledger_number,
            general_ledger_taxcode=general_ledger_taxcode,
            entitlement=entitlement,
            request_options=request_options,
        )
        return _response.data

    async def get_product(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Product:
        """
        Retrieves the details of an existing product.

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Success response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.product.get_product(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product(id, request_options=request_options)
        return _response.data

    async def update_product(
        self,
        id_: int,
        *,
        name: str,
        currency: Currency,
        vat: Vat,
        unit: str,
        id: typing.Optional[int] = OMIT,
        comment: typing.Optional[str] = OMIT,
        net_unit_price: typing.Optional[float] = OMIT,
        general_ledger_number: typing.Optional[str] = OMIT,
        general_ledger_taxcode: typing.Optional[str] = OMIT,
        entitlement: typing.Optional[Entitlement] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Update an existing product. Returns a product object if the update is succeded.

        Parameters
        ----------
        id_ : int

        name : str

        currency : Currency

        vat : Vat

        unit : str

        id : typing.Optional[int]

        comment : typing.Optional[str]

        net_unit_price : typing.Optional[float]

        general_ledger_number : typing.Optional[str]

        general_ledger_taxcode : typing.Optional[str]

        entitlement : typing.Optional[Entitlement]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Product updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Currency, Vat

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.product.update_product(
                id_=1,
                name="name",
                currency=Currency.AED,
                vat=Vat.ZERO,
                unit="unit",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_product(
            id_,
            name=name,
            currency=currency,
            vat=vat,
            unit=unit,
            id=id,
            comment=comment,
            net_unit_price=net_unit_price,
            general_ledger_number=general_ledger_number,
            general_ledger_taxcode=general_ledger_taxcode,
            entitlement=entitlement,
            request_options=request_options,
        )
        return _response.data

    async def delete_product(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing product.

        Parameters
        ----------
        id : int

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
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.product.delete_product(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_product(id, request_options=request_options)
        return _response.data
