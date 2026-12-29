

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.share_detail import ShareDetail
from .raw_client import AsyncRawSharesPublicClient, RawSharesPublicClient


class SharesPublicClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSharesPublicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSharesPublicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSharesPublicClient
        """
        return self._raw_client

    def open_share_pid_get(
        self,
        pid: str,
        *,
        sharry_password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareDetail:
        """
        Returns all details about a share.

        If the share is password protected, the password must be
        supplied using the header `Sharry-Password`. If it is not
        supplied, a 401 response is sent. If it is wrong, a 403
        response will be returned.

        Parameters
        ----------
        pid : str
            A public share identifier

        sharry_password : typing.Optional[str]
            The password to access a protected share. Must be
            percent-encoded.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareDetail
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_public.open_share_pid_get(
            pid="pid",
        )
        """
        _response = self._raw_client.open_share_pid_get(
            pid, sharry_password=sharry_password, request_options=request_options
        )
        return _response.data

    def open_share_pid_file_fid_get(
        self, pid: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Returns a file from a share.

        The response supports byte-serving and ETag.

        Parameters
        ----------
        pid : str
            A public share identifier

        fid : str
            A file identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_public.open_share_pid_file_fid_get(
            pid="pid",
            fid="fid",
        )
        """
        with self._raw_client.open_share_pid_file_fid_get(pid, fid, request_options=request_options) as r:
            yield from r.data

    def open_share_pid_zip_get(
        self,
        pid: str,
        *,
        file: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Streams files of a share as a single ZIP archive.

        When one or more `file` query parameters are provided, only those files
        are included in the archive and the size check is performed against the
        selected subset. When no `file` parameter is given, all files in the
        share are included.

        Returns 404 if the share is not found, if the ZIP download feature is
        disabled (zip-max-size = 0), or if the total size of the selected files
        exceeds the configured zip-max-size limit.

        Parameters
        ----------
        pid : str
            A public share identifier

        file : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            ID of a file to include in the ZIP archive. Repeat this parameter
            to select multiple files. When omitted, all files are included.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_public.open_share_pid_zip_get(
            pid="pid",
        )
        """
        with self._raw_client.open_share_pid_zip_get(pid, file=file, request_options=request_options) as r:
            yield from r.data


class AsyncSharesPublicClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSharesPublicClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSharesPublicClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSharesPublicClient
        """
        return self._raw_client

    async def open_share_pid_get(
        self,
        pid: str,
        *,
        sharry_password: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareDetail:
        """
        Returns all details about a share.

        If the share is password protected, the password must be
        supplied using the header `Sharry-Password`. If it is not
        supplied, a 401 response is sent. If it is wrong, a 403
        response will be returned.

        Parameters
        ----------
        pid : str
            A public share identifier

        sharry_password : typing.Optional[str]
            The password to access a protected share. Must be
            percent-encoded.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareDetail
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares_public.open_share_pid_get(
                pid="pid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.open_share_pid_get(
            pid, sharry_password=sharry_password, request_options=request_options
        )
        return _response.data

    async def open_share_pid_file_fid_get(
        self, pid: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Returns a file from a share.

        The response supports byte-serving and ETag.

        Parameters
        ----------
        pid : str
            A public share identifier

        fid : str
            A file identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares_public.open_share_pid_file_fid_get(
                pid="pid",
                fid="fid",
            )


        asyncio.run(main())
        """
        async with self._raw_client.open_share_pid_file_fid_get(pid, fid, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def open_share_pid_zip_get(
        self,
        pid: str,
        *,
        file: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Streams files of a share as a single ZIP archive.

        When one or more `file` query parameters are provided, only those files
        are included in the archive and the size check is performed against the
        selected subset. When no `file` parameter is given, all files in the
        share are included.

        Returns 404 if the share is not found, if the ZIP download feature is
        disabled (zip-max-size = 0), or if the total size of the selected files
        exceeds the configured zip-max-size limit.

        Parameters
        ----------
        pid : str
            A public share identifier

        file : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            ID of a file to include in the ZIP archive. Repeat this parameter
            to select multiple files. When omitted, all files are included.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares_public.open_share_pid_zip_get(
                pid="pid",
            )


        asyncio.run(main())
        """
        async with self._raw_client.open_share_pid_zip_get(pid, file=file, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
