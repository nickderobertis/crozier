

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.blob import Blob
from ..types.id_read_only import IdReadOnly
from ..types.response_default_resource import ResponseDefaultResource
from ..types.time_created import TimeCreated
from ..types.time_last_accessed import TimeLastAccessed
from ..types.time_updated import TimeUpdated
from ..types.url import Url
from .raw_client import AsyncRawBlobsClient, RawBlobsClient
from .types.get_blobs_response import GetBlobsResponse


OMIT = typing.cast(typing.Any, ...)


class BlobsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBlobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBlobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBlobsClient
        """
        return self._raw_client

    def get_blobs(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        hash: typing.Optional[str] = None,
        blob_key: typing.Optional[str] = None,
        content_type: typing.Optional[str] = None,
        filename: typing.Optional[str] = None,
        time_last_accessed: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetBlobsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        hash : typing.Optional[str]
            Filter based on the hash of the blob.

        blob_key : typing.Optional[str]
            Filter based on the unique blob_key

        content_type : typing.Optional[str]
            Filter based on the content type of the blob.

        filename : typing.Optional[str]
            Filter based on the filename of the blob.

        time_last_accessed : typing.Optional[str]
            Filter based on the last time the blob was accessed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetBlobsResponse
            A JSON object containing a list of blobs

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.blobs.get_blobs(
            after_id="56a88364e783152127d15340",
            before_id="56a88364e783152127d15340",
            from_id="56a88364e783152127d15340",
            populate="location,item",
            select="type,location.label",
            sort="-move_count,technology",
            until_id="56a88364e783152127d15340",
            id="5b7d6cbd7503c445552a1664",
        )
        """
        _response = self._raw_client.get_blobs(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            hash=hash,
            blob_key=blob_key,
            content_type=content_type,
            filename=filename,
            time_last_accessed=time_last_accessed,
            request_options=request_options,
        )
        return _response.data

    def add_blob(
        self,
        *,
        blob_key: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        download_url: typing.Optional[Url] = OMIT,
        filename: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_last_accessed: typing.Optional[TimeLastAccessed] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        upload_url: typing.Optional[Url] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        blob_key : typing.Optional[str]
            Unique key to the blob

        content_type : typing.Optional[str]
            Media type of the resource. Automatically detected when not given in a POST.

        download_url : typing.Optional[Url]

        filename : typing.Optional[str]
            Filename of the blob

        hash : typing.Optional[str]
            Hash of the blob

        id : typing.Optional[IdReadOnly]

        time_created : typing.Optional[TimeCreated]

        time_last_accessed : typing.Optional[TimeLastAccessed]

        time_updated : typing.Optional[TimeUpdated]

        upload_url : typing.Optional[Url]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.blobs.add_blob()
        """
        _response = self._raw_client.add_blob(
            blob_key=blob_key,
            content_type=content_type,
            download_url=download_url,
            filename=filename,
            hash=hash,
            id=id,
            time_created=time_created,
            time_last_accessed=time_last_accessed,
            time_updated=time_updated,
            upload_url=upload_url,
            url=url,
            request_options=request_options,
        )
        return _response.data

    def get_blob_metadata_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Blob:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blob
            A JSON object containing the blob

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.blobs.get_blob_metadata_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.get_blob_metadata_by_id(id, request_options=request_options)
        return _response.data

    def delete_blob(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.blobs.delete_blob(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.delete_blob(id, request_options=request_options)
        return _response.data

    def get_blob_by_id(
        self, id: str, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        filename : str
            Filename of the blob.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            The stored binary blob
        """
        with self._raw_client.get_blob_by_id(id, filename, request_options=request_options) as r:
            yield from r.data

    def upload_blob_by_id(
        self,
        id: str,
        *,
        file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Unique identifier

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
        client.blobs.upload_blob_by_id(
            id="5b8d0b717503c445552a1865",
        )
        """
        _response = self._raw_client.upload_blob_by_id(id, file=file, request_options=request_options)
        return _response.data


class AsyncBlobsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBlobsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBlobsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBlobsClient
        """
        return self._raw_client

    async def get_blobs(
        self,
        *,
        after: typing.Optional[dt.datetime] = None,
        after_id: typing.Optional[str] = None,
        before: typing.Optional[str] = None,
        before_id: typing.Optional[str] = None,
        from_: typing.Optional[str] = None,
        from_id: typing.Optional[str] = None,
        id_only: typing.Optional[bool] = None,
        limit: typing.Optional[int] = None,
        populate: typing.Optional[str] = None,
        results_only: typing.Optional[bool] = None,
        select: typing.Optional[str] = None,
        sort: typing.Optional[str] = None,
        until: typing.Optional[str] = None,
        until_id: typing.Optional[str] = None,
        timeout_s: typing.Optional[float] = None,
        id: typing.Optional[IdReadOnly] = None,
        time_created: typing.Optional[TimeCreated] = None,
        time_updated: typing.Optional[TimeUpdated] = None,
        hash: typing.Optional[str] = None,
        blob_key: typing.Optional[str] = None,
        content_type: typing.Optional[str] = None,
        filename: typing.Optional[str] = None,
        time_last_accessed: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetBlobsResponse:
        """
        Parameters
        ----------
        after : typing.Optional[dt.datetime]
            Limits on `time_created`, Marks the start of a range, optionally use `before` to set the end. Result output excludes the given timestamp.

        after_id : typing.Optional[str]
            Limits directly on `id`. Marks the start of a range, optionally use `before_id` to set the end. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        before : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `after` to set the start. Result output excludes the given timestamp.

        before_id : typing.Optional[str]
            Limits directly on `id`. Marks the end of a range, optionally use `after_id` to set the start. Result output excludes the given `id` value. Please note that `id` is in chronological order.

        from_ : typing.Optional[str]
            Limits on `time_created`. Marks the start of a range, optionally use `until` to set the end. Result output includes the given timestamp.

        from_id : typing.Optional[str]
            Limits on `id`. Marks the start of a range, optionally use `until_id` to set the end. Result output includes the given `id` value. Please note that `id` is in chronological order.

        id_only : typing.Optional[bool]
            Removes `url` fields from output and shows `_id` instead of `_url` in references.

        limit : typing.Optional[int]
            Sets the maximum number of returned resources. You may increase this number to large values, keep in mind that query times could become large. We advise you to use the pagination feature whenever you can.

        populate : typing.Optional[str]
            Expand a reference into the actual resource (lookup). You may add multiple fields by giving a comma separated value.

        results_only : typing.Optional[bool]
            Removes response envelope with information about query, only sends back a JSON array with the applicable resources.

        select : typing.Optional[str]
            Select which properties should be returned. You may add multiple fields by giving a comma separated value. Select can also be used together with populate: Specify the resource first, then a period(.) followed by the field.

        sort : typing.Optional[str]
            Allows you to sort on on or more fields in the resource. You may append a minus sign (`-`) to request reverse order (new to old).

        until : typing.Optional[str]
            Limits on `time_created`. Marks the end of a range, optionally use `from` to set the start. Result output includes the given timestamp.

        until_id : typing.Optional[str]
            Limits on `id`. Marks the end of a range, optionally use `from_id` to set the start. Result output includes the given `id` value. Please note that `id` is in chronological order.

        timeout_s : typing.Optional[float]
            Overrides the default query timeout (in seconds). A value of 0 means unlimited. IMPORTANT: using high timeouts in production code is strongly discouraged as it may lead to stability issues.

        id : typing.Optional[IdReadOnly]
            Unique identifier

        time_created : typing.Optional[TimeCreated]
            Filter on the time the resource was created.

        time_updated : typing.Optional[TimeUpdated]
            Filter on the time the resource was last updated

        hash : typing.Optional[str]
            Filter based on the hash of the blob.

        blob_key : typing.Optional[str]
            Filter based on the unique blob_key

        content_type : typing.Optional[str]
            Filter based on the content type of the blob.

        filename : typing.Optional[str]
            Filter based on the filename of the blob.

        time_last_accessed : typing.Optional[str]
            Filter based on the last time the blob was accessed

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetBlobsResponse
            A JSON object containing a list of blobs

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.blobs.get_blobs(
                after_id="56a88364e783152127d15340",
                before_id="56a88364e783152127d15340",
                from_id="56a88364e783152127d15340",
                populate="location,item",
                select="type,location.label",
                sort="-move_count,technology",
                until_id="56a88364e783152127d15340",
                id="5b7d6cbd7503c445552a1664",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_blobs(
            after=after,
            after_id=after_id,
            before=before,
            before_id=before_id,
            from_=from_,
            from_id=from_id,
            id_only=id_only,
            limit=limit,
            populate=populate,
            results_only=results_only,
            select=select,
            sort=sort,
            until=until,
            until_id=until_id,
            timeout_s=timeout_s,
            id=id,
            time_created=time_created,
            time_updated=time_updated,
            hash=hash,
            blob_key=blob_key,
            content_type=content_type,
            filename=filename,
            time_last_accessed=time_last_accessed,
            request_options=request_options,
        )
        return _response.data

    async def add_blob(
        self,
        *,
        blob_key: typing.Optional[str] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        download_url: typing.Optional[Url] = OMIT,
        filename: typing.Optional[str] = OMIT,
        hash: typing.Optional[str] = OMIT,
        id: typing.Optional[IdReadOnly] = OMIT,
        time_created: typing.Optional[TimeCreated] = OMIT,
        time_last_accessed: typing.Optional[TimeLastAccessed] = OMIT,
        time_updated: typing.Optional[TimeUpdated] = OMIT,
        upload_url: typing.Optional[Url] = OMIT,
        url: typing.Optional[Url] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        blob_key : typing.Optional[str]
            Unique key to the blob

        content_type : typing.Optional[str]
            Media type of the resource. Automatically detected when not given in a POST.

        download_url : typing.Optional[Url]

        filename : typing.Optional[str]
            Filename of the blob

        hash : typing.Optional[str]
            Hash of the blob

        id : typing.Optional[IdReadOnly]

        time_created : typing.Optional[TimeCreated]

        time_last_accessed : typing.Optional[TimeLastAccessed]

        time_updated : typing.Optional[TimeUpdated]

        upload_url : typing.Optional[Url]

        url : typing.Optional[Url]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the newly added resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.blobs.add_blob()


        asyncio.run(main())
        """
        _response = await self._raw_client.add_blob(
            blob_key=blob_key,
            content_type=content_type,
            download_url=download_url,
            filename=filename,
            hash=hash,
            id=id,
            time_created=time_created,
            time_last_accessed=time_last_accessed,
            time_updated=time_updated,
            upload_url=upload_url,
            url=url,
            request_options=request_options,
        )
        return _response.data

    async def get_blob_metadata_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Blob:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Blob
            A JSON object containing the blob

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.blobs.get_blob_metadata_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_blob_metadata_by_id(id, request_options=request_options)
        return _response.data

    async def delete_blob(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ResponseDefaultResource:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResponseDefaultResource
            A JSON object containing the deleted resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.blobs.delete_blob(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_blob(id, request_options=request_options)
        return _response.data

    async def get_blob_by_id(
        self, id: str, filename: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Parameters
        ----------
        id : str
            Unique identifier

        filename : str
            Filename of the blob.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            The stored binary blob
        """
        async with self._raw_client.get_blob_by_id(id, filename, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def upload_blob_by_id(
        self,
        id: str,
        *,
        file: typing.Optional[core.File] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : str
            Unique identifier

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
            await client.blobs.upload_blob_by_id(
                id="5b8d0b717503c445552a1865",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_blob_by_id(id, file=file, request_options=request_options)
        return _response.data
