

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_response_collection_map_string_string import ApiResponseCollectionMapStringString
from ..types.api_response_integer import ApiResponseInteger
from .raw_client import AsyncRawFileManagerApiClient, RawFileManagerApiClient


class FileManagerApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFileManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFileManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFileManagerApiClient
        """
        return self._raw_client

    def put_metadata(
        self,
        hash: str,
        *,
        user: typing.Optional[str] = None,
        expiration: typing.Optional[str] = None,
        keywords: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        hash : str

        user : typing.Optional[str]

        expiration : typing.Optional[str]

        keywords : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_manager_api.put_metadata(
            hash="hash",
        )
        """
        _response = self._raw_client.put_metadata(
            hash, user=user, expiration=expiration, keywords=keywords, request_options=request_options
        )
        return _response.data

    def get_file1(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            OK
        """
        with self._raw_client.get_file1(hash, request_options=request_options) as r:
            yield from r.data

    def delete_file(self, hash: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_manager_api.delete_file(
            hash="hash",
        )
        """
        _response = self._raw_client.delete_file(hash, request_options=request_options)
        return _response.data

    def get_file_head(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_manager_api.get_file_head(
            hash="hash",
        )
        """
        _response = self._raw_client.get_file_head(hash, request_options=request_options)
        return _response.headers

    def get_file_metadata(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        mission: typing.Optional[str] = None,
        mission_package: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        ascending: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseCollectionMapStringString:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        mission : typing.Optional[str]

        mission_package : typing.Optional[bool]

        name : typing.Optional[str]

        sort : typing.Optional[str]

        ascending : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionMapStringString
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_manager_api.get_file_metadata()
        """
        _response = self._raw_client.get_file_metadata(
            page=page,
            limit=limit,
            mission=mission,
            mission_package=mission_package,
            name=name,
            sort=sort,
            ascending=ascending,
            request_options=request_options,
        )
        return _response.data

    def get_file_count(
        self,
        *,
        mission: typing.Optional[str] = None,
        mission_package: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInteger:
        """
        Parameters
        ----------
        mission : typing.Optional[str]

        mission_package : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInteger
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.file_manager_api.get_file_count()
        """
        _response = self._raw_client.get_file_count(
            mission=mission, mission_package=mission_package, request_options=request_options
        )
        return _response.data


class AsyncFileManagerApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFileManagerApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFileManagerApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFileManagerApiClient
        """
        return self._raw_client

    async def put_metadata(
        self,
        hash: str,
        *,
        user: typing.Optional[str] = None,
        expiration: typing.Optional[str] = None,
        keywords: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        hash : str

        user : typing.Optional[str]

        expiration : typing.Optional[str]

        keywords : typing.Optional[typing.Union[str, typing.Sequence[str]]]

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
            await client.file_manager_api.put_metadata(
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_metadata(
            hash, user=user, expiration=expiration, keywords=keywords, request_options=request_options
        )
        return _response.data

    async def get_file1(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            OK
        """
        async with self._raw_client.get_file1(hash, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def delete_file(self, hash: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        hash : str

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
            await client.file_manager_api.delete_file(
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_file(hash, request_options=request_options)
        return _response.data

    async def get_file_head(
        self, hash: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        hash : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_manager_api.get_file_head(
                hash="hash",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file_head(hash, request_options=request_options)
        return _response.headers

    async def get_file_metadata(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        mission: typing.Optional[str] = None,
        mission_package: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        ascending: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseCollectionMapStringString:
        """
        Parameters
        ----------
        page : typing.Optional[int]

        limit : typing.Optional[int]

        mission : typing.Optional[str]

        mission_package : typing.Optional[bool]

        name : typing.Optional[str]

        sort : typing.Optional[str]

        ascending : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseCollectionMapStringString
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_manager_api.get_file_metadata()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file_metadata(
            page=page,
            limit=limit,
            mission=mission,
            mission_package=mission_package,
            name=name,
            sort=sort,
            ascending=ascending,
            request_options=request_options,
        )
        return _response.data

    async def get_file_count(
        self,
        *,
        mission: typing.Optional[str] = None,
        mission_package: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiResponseInteger:
        """
        Parameters
        ----------
        mission : typing.Optional[str]

        mission_package : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiResponseInteger
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.file_manager_api.get_file_count()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_file_count(
            mission=mission, mission_package=mission_package, request_options=request_options
        )
        return _response.data
