

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.basic_result import BasicResult
from ..types.share_detail import ShareDetail
from ..types.share_list import ShareList
from .raw_client import AsyncRawSharesClient, RawSharesClient


OMIT = typing.cast(typing.Any, ...)


class SharesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSharesClient
        """
        return self._raw_client

    def sec_share_search_get(
        self,
        *,
        q: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareList:
        """
        Returns a list of all shares of the current user.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        page : typing.Optional[int]
            The page number

        page_size : typing.Optional[int]
            The page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareList
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_search_get()
        """
        _response = self._raw_client.sec_share_search_get(
            q=q, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    def sec_share_id_get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ShareDetail:
        """
        Returns all details about a share.

        Parameters
        ----------
        id : str
            A share identifier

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
        client.shares.sec_share_id_get(
            id="id",
        )
        """
        _response = self._raw_client.sec_share_id_get(id, request_options=request_options)
        return _response.data

    def sec_share_id_delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> BasicResult:
        """
        Allows to delete a share and all associated files.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_delete(
            id="id",
        )
        """
        _response = self._raw_client.sec_share_id_delete(id, request_options=request_options)
        return _response.data

    def sec_share_id_name_post(
        self, id: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the name of the share.

        Parameters
        ----------
        id : str
            A share identifier

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_name_post(
            id="id",
            value="value",
        )
        """
        _response = self._raw_client.sec_share_id_name_post(id, value=value, request_options=request_options)
        return _response.data

    def sec_share_id_name_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        A name is optional and can be removed via this route.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_name_delete(
            id="id",
        )
        """
        _response = self._raw_client.sec_share_id_name_delete(id, request_options=request_options)
        return _response.data

    def sec_share_id_validity_post(
        self, id: str, *, value: int, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the validity property of the share to a new value.

        Parameters
        ----------
        id : str
            A share identifier

        value : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_validity_post(
            id="id",
            value=1000000,
        )
        """
        _response = self._raw_client.sec_share_id_validity_post(id, value=value, request_options=request_options)
        return _response.data

    def sec_share_id_description_post(
        self, id: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the description of share.

        Parameters
        ----------
        id : str
            A share identifier

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_description_post(
            id="id",
            value="value",
        )
        """
        _response = self._raw_client.sec_share_id_description_post(id, value=value, request_options=request_options)
        return _response.data

    def sec_share_id_maxviews_post(
        self, id: str, *, value: int, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the maximum downloads property.

        Parameters
        ----------
        id : str
            A share identifier

        value : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_maxviews_post(
            id="id",
            value=1000000,
        )
        """
        _response = self._raw_client.sec_share_id_maxviews_post(id, value=value, request_options=request_options)
        return _response.data

    def sec_share_id_password_post(
        self, id: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets or changes the password of the share. If the share
        already has a password defined, it must be given with the
        request. Otherwise it may be empty.

        Parameters
        ----------
        id : str
            A share identifier

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_password_post(
            id="id",
            value="value",
        )
        """
        _response = self._raw_client.sec_share_id_password_post(id, value=value, request_options=request_options)
        return _response.data

    def sec_share_id_password_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Removes the password that has been set for this share. If this
        share has no password set, a successful response is sent.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_password_delete(
            id="id",
        )
        """
        _response = self._raw_client.sec_share_id_password_delete(id, request_options=request_options)
        return _response.data

    def sec_share_id_publish_post(
        self, id: str, *, reuse_id: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        A share can be published. That means it is accessible by
        everyone (no access protection!) using a different url and id.
        This link can then be shared. Once the validity time is
        expired, the public link won't work anymore.

        If the share is already published, this is a no-op (resulting
        in a successful response).

        If the share was previously published the request can control,
        wether the old id should be reused (resulting in the same
        links as before), or a new random one should be generated.

        Parameters
        ----------
        id : str
            A share identifier

        reuse_id : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_publish_post(
            id="id",
            reuse_id=True,
        )
        """
        _response = self._raw_client.sec_share_id_publish_post(id, reuse_id=reuse_id, request_options=request_options)
        return _response.data

    def sec_share_id_publish_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        If a share is currently published it can be un-published using
        this endpoint.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_publish_delete(
            id="id",
        )
        """
        _response = self._raw_client.sec_share_id_publish_delete(id, request_options=request_options)
        return _response.data

    def sec_share_id_file_fid_get(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Returns a file from a share.

        The response supports byte-serving and ETag.

        Parameters
        ----------
        id : str
            A share identifier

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
        client.shares.sec_share_id_file_fid_get(
            id="id",
            fid="fid",
        )
        """
        with self._raw_client.sec_share_id_file_fid_get(id, fid, request_options=request_options) as r:
            yield from r.data

    def sec_share_id_file_fid_delete(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Deletes a file from a share.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares.sec_share_id_file_fid_delete(
            id="id",
            fid="fid",
        )
        """
        _response = self._raw_client.sec_share_id_file_fid_delete(id, fid, request_options=request_options)
        return _response.data

    def sec_share_id_zip_get(
        self,
        id: str,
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
        id : str
            A share identifier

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
        client.shares.sec_share_id_zip_get(
            id="id",
        )
        """
        with self._raw_client.sec_share_id_zip_get(id, file=file, request_options=request_options) as r:
            yield from r.data


class AsyncSharesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSharesClient
        """
        return self._raw_client

    async def sec_share_search_get(
        self,
        *,
        q: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ShareList:
        """
        Returns a list of all shares of the current user.

        Parameters
        ----------
        q : typing.Optional[str]
            A query string

        page : typing.Optional[int]
            The page number

        page_size : typing.Optional[int]
            The page size

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareList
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
            await client.shares.sec_share_search_get()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_search_get(
            q=q, page=page, page_size=page_size, request_options=request_options
        )
        return _response.data

    async def sec_share_id_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ShareDetail:
        """
        Returns all details about a share.

        Parameters
        ----------
        id : str
            A share identifier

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
            await client.shares.sec_share_id_get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_get(id, request_options=request_options)
        return _response.data

    async def sec_share_id_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Allows to delete a share and all associated files.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_delete(id, request_options=request_options)
        return _response.data

    async def sec_share_id_name_post(
        self, id: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the name of the share.

        Parameters
        ----------
        id : str
            A share identifier

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_name_post(
                id="id",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_name_post(id, value=value, request_options=request_options)
        return _response.data

    async def sec_share_id_name_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        A name is optional and can be removed via this route.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_name_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_name_delete(id, request_options=request_options)
        return _response.data

    async def sec_share_id_validity_post(
        self, id: str, *, value: int, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the validity property of the share to a new value.

        Parameters
        ----------
        id : str
            A share identifier

        value : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_validity_post(
                id="id",
                value=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_validity_post(id, value=value, request_options=request_options)
        return _response.data

    async def sec_share_id_description_post(
        self, id: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the description of share.

        Parameters
        ----------
        id : str
            A share identifier

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_description_post(
                id="id",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_description_post(
            id, value=value, request_options=request_options
        )
        return _response.data

    async def sec_share_id_maxviews_post(
        self, id: str, *, value: int, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets the maximum downloads property.

        Parameters
        ----------
        id : str
            A share identifier

        value : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_maxviews_post(
                id="id",
                value=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_maxviews_post(id, value=value, request_options=request_options)
        return _response.data

    async def sec_share_id_password_post(
        self, id: str, *, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Sets or changes the password of the share. If the share
        already has a password defined, it must be given with the
        request. Otherwise it may be empty.

        Parameters
        ----------
        id : str
            A share identifier

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_password_post(
                id="id",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_password_post(id, value=value, request_options=request_options)
        return _response.data

    async def sec_share_id_password_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Removes the password that has been set for this share. If this
        share has no password set, a successful response is sent.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_password_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_password_delete(id, request_options=request_options)
        return _response.data

    async def sec_share_id_publish_post(
        self, id: str, *, reuse_id: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        A share can be published. That means it is accessible by
        everyone (no access protection!) using a different url and id.
        This link can then be shared. Once the validity time is
        expired, the public link won't work anymore.

        If the share is already published, this is a no-op (resulting
        in a successful response).

        If the share was previously published the request can control,
        wether the old id should be reused (resulting in the same
        links as before), or a new random one should be generated.

        Parameters
        ----------
        id : str
            A share identifier

        reuse_id : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_publish_post(
                id="id",
                reuse_id=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_publish_post(
            id, reuse_id=reuse_id, request_options=request_options
        )
        return _response.data

    async def sec_share_id_publish_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        If a share is currently published it can be un-published using
        this endpoint.

        Parameters
        ----------
        id : str
            A share identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_publish_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_publish_delete(id, request_options=request_options)
        return _response.data

    async def sec_share_id_file_fid_get(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Returns a file from a share.

        The response supports byte-serving and ETag.

        Parameters
        ----------
        id : str
            A share identifier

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
            await client.shares.sec_share_id_file_fid_get(
                id="id",
                fid="fid",
            )


        asyncio.run(main())
        """
        async with self._raw_client.sec_share_id_file_fid_get(id, fid, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def sec_share_id_file_fid_delete(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> BasicResult:
        """
        Deletes a file from a share.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BasicResult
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
            await client.shares.sec_share_id_file_fid_delete(
                id="id",
                fid="fid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_share_id_file_fid_delete(id, fid, request_options=request_options)
        return _response.data

    async def sec_share_id_zip_get(
        self,
        id: str,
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
        id : str
            A share identifier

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
            await client.shares.sec_share_id_zip_get(
                id="id",
            )


        asyncio.run(main())
        """
        async with self._raw_client.sec_share_id_zip_get(id, file=file, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
