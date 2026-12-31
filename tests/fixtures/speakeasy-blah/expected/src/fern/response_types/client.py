

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.days import Days
from ..types.person import Person
from .raw_client import AsyncRawResponseTypesClient, RawResponseTypesClient
from .types.get_string_enum_array_request_type import GetStringEnumArrayRequestType
from .types.returnresponsewithenums_response import ReturnresponsewithenumsResponse


class ResponseTypesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResponseTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResponseTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResponseTypesClient
        """
        return self._raw_client

    def get_integer(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Gets a integer response

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_integer()
        """
        _response = self._raw_client.get_integer(request_options=request_options)
        return _response.data

    def get_binary(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Iterator[bytes]:
        """
        gets a binary object

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_binary()
        """
        with self._raw_client.get_binary(request_options=request_options) as r:
            yield from r.data

    def get_precision(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_precision()
        """
        _response = self._raw_client.get_precision(request_options=request_options)
        return _response.data

    def get_model_array(
        self, *, array: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Person]:
        """
        Parameters
        ----------
        array : bool


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Person]


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_model_array(
            array=True,
        )
        """
        _response = self._raw_client.get_model_array(array=array, request_options=request_options)
        return _response.data

    def get_long(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_long()
        """
        _response = self._raw_client.get_long(request_options=request_options)
        return _response.data

    def get_date_array(
        self, *, array: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[dt.date]:
        """
        Parameters
        ----------
        array : bool


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[dt.date]


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_date_array(
            array=True,
        )
        """
        _response = self._raw_client.get_date_array(array=array, request_options=request_options)
        return _response.data

    def getcontenttypeheaders(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.response_types.getcontenttypeheaders()
        """
        _response = self._raw_client.getcontenttypeheaders(request_options=request_options)
        return _response.data

    def get_unix_date_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_unix_date_time()
        """
        _response = self._raw_client.get_unix_date_time(request_options=request_options)
        return _response.data

    def get1123date_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get1123date_time()
        """
        _response = self._raw_client.get1123date_time(request_options=request_options)
        return _response.data

    def get_headers(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.response_types.get_headers()
        """
        _response = self._raw_client.get_headers(request_options=request_options)
        return _response.data

    def get_boolean(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_boolean()
        """
        _response = self._raw_client.get_boolean(request_options=request_options)
        return _response.data

    def get3339datetime(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get3339datetime()
        """
        _response = self._raw_client.get3339datetime(request_options=request_options)
        return _response.data

    def get_dynamic(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.get_dynamic()
        """
        _response = self._raw_client.get_dynamic(request_options=request_options)
        return _response.data

    def returnresponsewithenums(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReturnresponsewithenumsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReturnresponsewithenumsResponse


        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.response_types.returnresponsewithenums()
        """
        _response = self._raw_client.returnresponsewithenums(request_options=request_options)
        return _response.data

    def get_string_enum_array(
        self,
        *,
        array: bool,
        type: GetStringEnumArrayRequestType,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Days]:
        """
        Parameters
        ----------
        array : bool


        type : GetStringEnumArrayRequestType


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Days]


        Examples
        --------
        from fern.response_types import GetStringEnumArrayRequestType

        from fern import FernApi

        client = FernApi()
        client.response_types.get_string_enum_array(
            array=True,
            type=GetStringEnumArrayRequestType.STRING,
        )
        """
        _response = self._raw_client.get_string_enum_array(array=array, type=type, request_options=request_options)
        return _response.data


class AsyncResponseTypesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResponseTypesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResponseTypesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResponseTypesClient
        """
        return self._raw_client

    async def get_integer(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Gets a integer response

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_integer()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_integer(request_options=request_options)
        return _response.data

    async def get_binary(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        gets a binary object

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_binary()


        asyncio.run(main())
        """
        async with self._raw_client.get_binary(request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_precision(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_precision()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_precision(request_options=request_options)
        return _response.data

    async def get_model_array(
        self, *, array: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Person]:
        """
        Parameters
        ----------
        array : bool


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Person]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_model_array(
                array=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_model_array(array=array, request_options=request_options)
        return _response.data

    async def get_long(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_long()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_long(request_options=request_options)
        return _response.data

    async def get_date_array(
        self, *, array: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[dt.date]:
        """
        Parameters
        ----------
        array : bool


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[dt.date]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_date_array(
                array=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_date_array(array=array, request_options=request_options)
        return _response.data

    async def getcontenttypeheaders(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.response_types.getcontenttypeheaders()


        asyncio.run(main())
        """
        _response = await self._raw_client.getcontenttypeheaders(request_options=request_options)
        return _response.data

    async def get_unix_date_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_unix_date_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_unix_date_time(request_options=request_options)
        return _response.data

    async def get1123date_time(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get1123date_time()


        asyncio.run(main())
        """
        _response = await self._raw_client.get1123date_time(request_options=request_options)
        return _response.data

    async def get_headers(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.response_types.get_headers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_headers(request_options=request_options)
        return _response.data

    async def get_boolean(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_boolean()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_boolean(request_options=request_options)
        return _response.data

    async def get3339datetime(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get3339datetime()


        asyncio.run(main())
        """
        _response = await self._raw_client.get3339datetime(request_options=request_options)
        return _response.data

    async def get_dynamic(self, *, request_options: typing.Optional[RequestOptions] = None) -> str:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_dynamic()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_dynamic(request_options=request_options)
        return _response.data

    async def returnresponsewithenums(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReturnresponsewithenumsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReturnresponsewithenumsResponse


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.returnresponsewithenums()


        asyncio.run(main())
        """
        _response = await self._raw_client.returnresponsewithenums(request_options=request_options)
        return _response.data

    async def get_string_enum_array(
        self,
        *,
        array: bool,
        type: GetStringEnumArrayRequestType,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Days]:
        """
        Parameters
        ----------
        array : bool


        type : GetStringEnumArrayRequestType


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Days]


        Examples
        --------
        import asyncio

        from fern.response_types import GetStringEnumArrayRequestType

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.response_types.get_string_enum_array(
                array=True,
                type=GetStringEnumArrayRequestType.STRING,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_string_enum_array(
            array=array, type=type, request_options=request_options
        )
        return _response.data
