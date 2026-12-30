

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMetadataApiClient, RawMetadataApiClient


OMIT = typing.cast(typing.Any, ...)


class MetadataApiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetadataApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetadataApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetadataApiClient
        """
        return self._raw_client

    def set_metadata(
        self, hash: str, metadata: str, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        hash : str

        metadata : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.metadata_api.set_metadata(
            hash="hash",
            metadata="metadata",
            request="string",
        )
        """
        _response = self._raw_client.set_metadata(hash, metadata, request=request, request_options=request_options)
        return _response.data

    def set_metadata_keywords(
        self, hash: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        hash : str

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.metadata_api.set_metadata_keywords(
            hash="hash",
            request=["string"],
        )
        """
        _response = self._raw_client.set_metadata_keywords(hash, request=request, request_options=request_options)
        return _response.data

    def set_expiration(
        self, hash: str, *, expiration: int, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        hash : str

        expiration : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.metadata_api.set_expiration(
            hash="hash",
            expiration=1000000,
        )
        """
        _response = self._raw_client.set_expiration(hash, expiration=expiration, request_options=request_options)
        return _response.data


class AsyncMetadataApiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetadataApiClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetadataApiClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetadataApiClient
        """
        return self._raw_client

    async def set_metadata(
        self, hash: str, metadata: str, *, request: str, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        hash : str

        metadata : str

        request : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata_api.set_metadata(
                hash="hash",
                metadata="metadata",
                request="string",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_metadata(
            hash, metadata, request=request, request_options=request_options
        )
        return _response.data

    async def set_metadata_keywords(
        self, hash: str, *, request: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        hash : str

        request : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata_api.set_metadata_keywords(
                hash="hash",
                request=["string"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_metadata_keywords(hash, request=request, request_options=request_options)
        return _response.data

    async def set_expiration(
        self, hash: str, *, expiration: int, request_options: typing.Optional[RequestOptions] = None
    ) -> str:
        """
        Parameters
        ----------
        hash : str

        expiration : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.metadata_api.set_expiration(
                hash="hash",
                expiration=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_expiration(hash, expiration=expiration, request_options=request_options)
        return _response.data
