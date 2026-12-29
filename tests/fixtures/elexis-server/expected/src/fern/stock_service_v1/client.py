

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.stock import Stock
from ..types.stock_entry import StockEntry
from .raw_client import AsyncRawStockServiceV1Client, RawStockServiceV1Client


OMIT = typing.cast(typing.Any, ...)


class StockServiceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStockServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStockServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStockServiceV1Client
        """
        return self._raw_client

    def list_stocks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Stock]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Stock]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.stock_service_v1.list_stocks()
        """
        _response = self._raw_client.list_stocks(request_options=request_options)
        return _response.data

    def create_stock(
        self,
        *,
        id: str,
        code: str,
        commissioning_system: bool,
        description: typing.Optional[str] = OMIT,
        driver_config: typing.Optional[str] = OMIT,
        driver_uuid: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        responsible_contact_id: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stock:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        id : str
            System ID

        code : str
            Stock Code

        commissioning_system : bool

        description : typing.Optional[str]

        driver_config : typing.Optional[str]

        driver_uuid : typing.Optional[str]

        location : typing.Optional[str]

        owner : typing.Optional[str]

        priority : typing.Optional[int]

        responsible_contact_id : typing.Optional[str]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stock
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.stock_service_v1.create_stock(
            id="id",
            code="code",
            commissioning_system=True,
        )
        """
        _response = self._raw_client.create_stock(
            id=id,
            code=code,
            commissioning_system=commissioning_system,
            description=description,
            driver_config=driver_config,
            driver_uuid=driver_uuid,
            location=location,
            owner=owner,
            priority=priority,
            responsible_contact_id=responsible_contact_id,
            status=status,
            request_options=request_options,
        )
        return _response.data

    def list_stock_entries(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[StockEntry]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        stock_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StockEntry]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.stock_service_v1.list_stock_entries(
            stock_id="stockId",
        )
        """
        _response = self._raw_client.list_stock_entries(stock_id, request_options=request_options)
        return _response.data

    def outlay_article_on_stock_commissioning_system(
        self, stock_id: str, *, stock_entry_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        stock_id : str

        stock_entry_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.stock_service_v1.outlay_article_on_stock_commissioning_system(
            stock_id="stockId",
            stock_entry_id="stockEntryId",
        )
        """
        _response = self._raw_client.outlay_article_on_stock_commissioning_system(
            stock_id, stock_entry_id=stock_entry_id, request_options=request_options
        )
        return _response.data

    def start_stock_commissioning_system(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        stock_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.stock_service_v1.start_stock_commissioning_system(
            stock_id="stockId",
        )
        """
        _response = self._raw_client.start_stock_commissioning_system(stock_id, request_options=request_options)
        return _response.data

    def stop_stock_commissioning_system(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        stock_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.stock_service_v1.stop_stock_commissioning_system(
            stock_id="stockId",
        )
        """
        _response = self._raw_client.stop_stock_commissioning_system(stock_id, request_options=request_options)
        return _response.data

    def synchronize_stock_from_stock_commissioning_system(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        stock_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.stock_service_v1.synchronize_stock_from_stock_commissioning_system(
            stock_id="stockId",
        )
        """
        _response = self._raw_client.synchronize_stock_from_stock_commissioning_system(
            stock_id, request_options=request_options
        )
        return _response.data


class AsyncStockServiceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStockServiceV1Client(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStockServiceV1Client:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStockServiceV1Client
        """
        return self._raw_client

    async def list_stocks(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Stock]:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Stock]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stock_service_v1.list_stocks()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_stocks(request_options=request_options)
        return _response.data

    async def create_stock(
        self,
        *,
        id: str,
        code: str,
        commissioning_system: bool,
        description: typing.Optional[str] = OMIT,
        driver_config: typing.Optional[str] = OMIT,
        driver_uuid: typing.Optional[str] = OMIT,
        location: typing.Optional[str] = OMIT,
        owner: typing.Optional[str] = OMIT,
        priority: typing.Optional[int] = OMIT,
        responsible_contact_id: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Stock:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        id : str
            System ID

        code : str
            Stock Code

        commissioning_system : bool

        description : typing.Optional[str]

        driver_config : typing.Optional[str]

        driver_uuid : typing.Optional[str]

        location : typing.Optional[str]

        owner : typing.Optional[str]

        priority : typing.Optional[int]

        responsible_contact_id : typing.Optional[str]

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stock
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stock_service_v1.create_stock(
                id="id",
                code="code",
                commissioning_system=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_stock(
            id=id,
            code=code,
            commissioning_system=commissioning_system,
            description=description,
            driver_config=driver_config,
            driver_uuid=driver_uuid,
            location=location,
            owner=owner,
            priority=priority,
            responsible_contact_id=responsible_contact_id,
            status=status,
            request_options=request_options,
        )
        return _response.data

    async def list_stock_entries(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[StockEntry]:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        stock_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[StockEntry]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stock_service_v1.list_stock_entries(
                stock_id="stockId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_stock_entries(stock_id, request_options=request_options)
        return _response.data

    async def outlay_article_on_stock_commissioning_system(
        self, stock_id: str, *, stock_entry_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        stock_id : str

        stock_entry_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stock_service_v1.outlay_article_on_stock_commissioning_system(
                stock_id="stockId",
                stock_entry_id="stockEntryId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.outlay_article_on_stock_commissioning_system(
            stock_id, stock_entry_id=stock_entry_id, request_options=request_options
        )
        return _response.data

    async def start_stock_commissioning_system(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        stock_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stock_service_v1.start_stock_commissioning_system(
                stock_id="stockId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.start_stock_commissioning_system(stock_id, request_options=request_options)
        return _response.data

    async def stop_stock_commissioning_system(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access,ict-administrator<br>

        Parameters
        ----------
        stock_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stock_service_v1.stop_stock_commissioning_system(
                stock_id="stockId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.stop_stock_commissioning_system(stock_id, request_options=request_options)
        return _response.data

    async def synchronize_stock_from_stock_commissioning_system(
        self, stock_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        <b>Roles Required:</b> api-access<br>

        Parameters
        ----------
        stock_id : str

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
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.stock_service_v1.synchronize_stock_from_stock_commissioning_system(
                stock_id="stockId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.synchronize_stock_from_stock_commissioning_system(
            stock_id, request_options=request_options
        )
        return _response.data
