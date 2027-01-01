

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.files import Files
from ..types.query import Query
from .raw_client import AsyncRawUtilitiesClient, RawUtilitiesClient
from .types.export_request_format import ExportRequestFormat
from .types.hash_generate_response import HashGenerateResponse
from .types.hash_verify_response import HashVerifyResponse
from .types.random_response import RandomResponse


OMIT = typing.cast(typing.Any, ...)


class UtilitiesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUtilitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUtilitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUtilitiesClient
        """
        return self._raw_client

    def hash_generate(
        self, *, string: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HashGenerateResponse:
        """
        Generate a hash for a given string.

        Parameters
        ----------
        string : str
            String to hash.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HashGenerateResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.utilities.hash_generate(
            string="string",
        )
        """
        _response = self._raw_client.hash_generate(string=string, request_options=request_options)
        return _response.data

    def hash_verify(
        self, *, string: str, hash: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HashVerifyResponse:
        """
        Generate a hash for a given string.

        Parameters
        ----------
        string : str
            String to hash.

        hash : str
            Hash you want to verify against.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HashVerifyResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.utilities.hash_verify(
            string="string",
            hash="hash",
        )
        """
        _response = self._raw_client.hash_verify(string=string, hash=hash, request_options=request_options)
        return _response.data

    def sort(
        self,
        collection: str,
        *,
        item: typing.Optional[float] = OMIT,
        to: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Re-sort items in collection based on start and to value of item

        Parameters
        ----------
        collection : str
            Collection identifier

        item : typing.Optional[float]
            Primary key of item to move

        to : typing.Optional[float]
            Primary key of item where to move the current item to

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
        client.utilities.sort(
            collection="collection",
        )
        """
        _response = self._raw_client.sort(collection, item=item, to=to, request_options=request_options)
        return _response.data

    def import_(
        self,
        collection: str,
        *,
        file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Import multiple records from a JSON or CSV file into a collection.

        Parameters
        ----------
        collection : str
            Collection identifier

        file : typing.Optional[core.File]
            See core.File for more documentation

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
        client.utilities.import_(
            collection="collection",
        )
        """
        _response = self._raw_client.import_(collection, file=file, request_options=request_options)
        return _response.data

    def export(
        self,
        collection: str,
        *,
        format: ExportRequestFormat,
        query: Query,
        file: Files,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Export a larger data set to a file in the File Library

        Parameters
        ----------
        collection : str
            Collection identifier

        format : ExportRequestFormat
            What file format to save the export to. One of csv, csv_utf8, xml, json, yaml

        query : Query

        file : Files

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern.utilities import ExportRequestFormat

        from fern import FernApi, Files, Query

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.utilities.export(
            collection="collection",
            format=ExportRequestFormat.CSV,
            query=Query(),
            file=Files(),
        )
        """
        _response = self._raw_client.export(
            collection, format=format, query=query, file=file, request_options=request_options
        )
        return _response.data

    def clear_cache(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Resets both the data and schema cache of Directus.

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

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.utilities.clear_cache()
        """
        _response = self._raw_client.clear_cache(request_options=request_options)
        return _response.data

    def random(
        self, *, length: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> RandomResponse:
        """
        Returns a random string of given length.

        Parameters
        ----------
        length : typing.Optional[int]
            Length of the random string.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RandomResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.utilities.random()
        """
        _response = self._raw_client.random(length=length, request_options=request_options)
        return _response.data


class AsyncUtilitiesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUtilitiesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUtilitiesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUtilitiesClient
        """
        return self._raw_client

    async def hash_generate(
        self, *, string: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HashGenerateResponse:
        """
        Generate a hash for a given string.

        Parameters
        ----------
        string : str
            String to hash.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HashGenerateResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.utilities.hash_generate(
                string="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.hash_generate(string=string, request_options=request_options)
        return _response.data

    async def hash_verify(
        self, *, string: str, hash: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HashVerifyResponse:
        """
        Generate a hash for a given string.

        Parameters
        ----------
        string : str
            String to hash.

        hash : str
            Hash you want to verify against.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HashVerifyResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.utilities.hash_verify(
                string="string",
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.hash_verify(string=string, hash=hash, request_options=request_options)
        return _response.data

    async def sort(
        self,
        collection: str,
        *,
        item: typing.Optional[float] = OMIT,
        to: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Re-sort items in collection based on start and to value of item

        Parameters
        ----------
        collection : str
            Collection identifier

        item : typing.Optional[float]
            Primary key of item to move

        to : typing.Optional[float]
            Primary key of item where to move the current item to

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
            await client.utilities.sort(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sort(collection, item=item, to=to, request_options=request_options)
        return _response.data

    async def import_(
        self,
        collection: str,
        *,
        file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Import multiple records from a JSON or CSV file into a collection.

        Parameters
        ----------
        collection : str
            Collection identifier

        file : typing.Optional[core.File]
            See core.File for more documentation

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
            await client.utilities.import_(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.import_(collection, file=file, request_options=request_options)
        return _response.data

    async def export(
        self,
        collection: str,
        *,
        format: ExportRequestFormat,
        query: Query,
        file: Files,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Export a larger data set to a file in the File Library

        Parameters
        ----------
        collection : str
            Collection identifier

        format : ExportRequestFormat
            What file format to save the export to. One of csv, csv_utf8, xml, json, yaml

        query : Query

        file : Files

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern.utilities import ExportRequestFormat

        from fern import AsyncFernApi, Files, Query

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.utilities.export(
                collection="collection",
                format=ExportRequestFormat.CSV,
                query=Query(),
                file=Files(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.export(
            collection, format=format, query=query, file=file, request_options=request_options
        )
        return _response.data

    async def clear_cache(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Resets both the data and schema cache of Directus.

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

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.utilities.clear_cache()


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_cache(request_options=request_options)
        return _response.data

    async def random(
        self, *, length: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> RandomResponse:
        """
        Returns a random string of given length.

        Parameters
        ----------
        length : typing.Optional[int]
            Length of the random string.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RandomResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.utilities.random()


        asyncio.run(main())
        """
        _response = await self._raw_client.random(length=length, request_options=request_options)
        return _response.data
