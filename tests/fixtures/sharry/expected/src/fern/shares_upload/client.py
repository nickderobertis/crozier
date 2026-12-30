

import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.basic_result import BasicResult
from ..types.id_result import IdResult
from ..types.share_properties import ShareProperties
from .raw_client import AsyncRawSharesUploadClient, RawSharesUploadClient


OMIT = typing.cast(typing.Any, ...)


class SharesUploadClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSharesUploadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSharesUploadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSharesUploadClient
        """
        return self._raw_client

    def sec_upload_post(
        self,
        *,
        meta: typing.Optional[ShareProperties] = OMIT,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        Allows to create a new share by uploading data using
        `multipart/form-data` requests. All requests must have content
        type `multipart/form-data`.

        All parts of a `multipart/form-data` request are treated as
        files except if one with name *"meta"* is found. This is
        expected to contain a JSON structure with the metadata
        (validity, password etc). If this is missing, default values
        will be used. All other parts are added as files to the new
        share. It is allowed to send only a "meta" part or even an
        empty body. In these cases the new share will be created
        without files..

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        meta : typing.Optional[ShareProperties]

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_upload.sec_upload_post()
        """
        _response = self._raw_client.sec_upload_post(meta=meta, file=file, request_options=request_options)
        return _response.data

    def sec_upload_new_post(
        self,
        *,
        validity: int,
        max_views: int,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        This endpoint allows to only upload json data to create a new
        empty share.

        The same thing can be achieved by using `multipart/form-data`
        requests to the `/sec/upload` endpoint containing only one part
        named "meta". But this endpoint may be more convenient to use.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        validity : int

        max_views : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_upload.sec_upload_new_post(
            validity=1,
            max_views=1,
        )
        """
        _response = self._raw_client.sec_upload_new_post(
            validity=validity,
            max_views=max_views,
            name=name,
            description=description,
            password=password,
            request_options=request_options,
        )
        return _response.data

    def sec_upload_id_files_add(
        self,
        id: str,
        *,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        This endpoint can be used to add more files to an existing
        share. It must be a `multipart/form-data` request, where each
        part results in a new file added to the share.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        id : str
            A share identifier

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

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
        client.shares_upload.sec_upload_id_files_add(
            id="id",
        )
        """
        _response = self._raw_client.sec_upload_id_files_add(id, file=file, request_options=request_options)
        return _response.data

    def sec_upload_id_files_tus_post(
        self,
        id: str,
        *,
        upload_length: int,
        sharry_file_name: typing.Optional[str] = None,
        sharry_file_type: typing.Optional[str] = None,
        sharry_file_length: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new (empty) file via tus' *creation* extension.

        This follows the tus protocol, but uses different headers for
        transporting the filename and filetype. While the tus protocol
        defines a `Upload-Metadata` header, what it can contain is not
        specified. It requires custom negotiation between server and
        client, so we can as well use different headers that are
        easier to read and write:

        - `Sharry-File-Name` specifies the filename (percent-encoded)
        - `Sharry-File-Type` specifies the content type
        - `Sharry-File-Length` can be used to specifiy the total
          length in bytes. If not found `Upload-Length` is used.

        The total length must be specified, name and content type are
        optional.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        upload_length : int

        sharry_file_name : typing.Optional[str]

        sharry_file_type : typing.Optional[str]

        sharry_file_length : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_upload.sec_upload_id_files_tus_post(
            id="id",
            upload_length=1000000,
        )
        """
        _response = self._raw_client.sec_upload_id_files_tus_post(
            id,
            upload_length=upload_length,
            sharry_file_name=sharry_file_name,
            sharry_file_type=sharry_file_type,
            sharry_file_length=sharry_file_length,
            request_options=request_options,
        )
        return _response.data

    def sec_upload_id_files_tus_fid_patch(
        self, id: str, fid: str, *, upload_offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Endpoint for receiving the binary data belonging to a file.
        The file must have been created before using a POST request to
        the parent path url.

        The `Upload-Offset` header must be specified, it may be set to
        `0`.

        You may also use the `POST` method instead.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        upload_offset : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_upload.sec_upload_id_files_tus_fid_patch(
            id="id",
            fid="fid",
            upload_offset=1000000,
        )
        """
        _response = self._raw_client.sec_upload_id_files_tus_fid_patch(
            id, fid, upload_offset=upload_offset, request_options=request_options
        )
        return _response.data

    def sec_upload_id_files_tus_fid_head(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Returns the upload status of the file. Returns the total
        expected length and the number of bytes that have really been
        saved. This is used by clients to determine the next
        `Upload-Offset` to use.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )
        client.shares_upload.sec_upload_id_files_tus_fid_head(
            id="id",
            fid="fid",
        )
        """
        _response = self._raw_client.sec_upload_id_files_tus_fid_head(id, fid, request_options=request_options)
        return _response.headers


class AsyncSharesUploadClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSharesUploadClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSharesUploadClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSharesUploadClient
        """
        return self._raw_client

    async def sec_upload_post(
        self,
        *,
        meta: typing.Optional[ShareProperties] = OMIT,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        Allows to create a new share by uploading data using
        `multipart/form-data` requests. All requests must have content
        type `multipart/form-data`.

        All parts of a `multipart/form-data` request are treated as
        files except if one with name *"meta"* is found. This is
        expected to contain a JSON structure with the metadata
        (validity, password etc). If this is missing, default values
        will be used. All other parts are added as files to the new
        share. It is allowed to send only a "meta" part or even an
        empty body. In these cases the new share will be created
        without files..

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        meta : typing.Optional[ShareProperties]

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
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
            await client.shares_upload.sec_upload_post()


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_upload_post(meta=meta, file=file, request_options=request_options)
        return _response.data

    async def sec_upload_new_post(
        self,
        *,
        validity: int,
        max_views: int,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> IdResult:
        """
        This endpoint allows to only upload json data to create a new
        empty share.

        The same thing can be achieved by using `multipart/form-data`
        requests to the `/sec/upload` endpoint containing only one part
        named "meta". But this endpoint may be more convenient to use.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        validity : int

        max_views : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        password : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IdResult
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
            await client.shares_upload.sec_upload_new_post(
                validity=1,
                max_views=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_upload_new_post(
            validity=validity,
            max_views=max_views,
            name=name,
            description=description,
            password=password,
            request_options=request_options,
        )
        return _response.data

    async def sec_upload_id_files_add(
        self,
        id: str,
        *,
        file: typing.Optional[typing.List[core.File]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BasicResult:
        """
        This endpoint can be used to add more files to an existing
        share. It must be a `multipart/form-data` request, where each
        part results in a new file added to the share.

        If this route is at `/alias/` a `Sharry-Alias` header is
        required.

        Parameters
        ----------
        id : str
            A share identifier

        file : typing.Optional[typing.List[core.File]]
            See core.File for more documentation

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
            await client.shares_upload.sec_upload_id_files_add(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_upload_id_files_add(id, file=file, request_options=request_options)
        return _response.data

    async def sec_upload_id_files_tus_post(
        self,
        id: str,
        *,
        upload_length: int,
        sharry_file_name: typing.Optional[str] = None,
        sharry_file_type: typing.Optional[str] = None,
        sharry_file_length: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Create a new (empty) file via tus' *creation* extension.

        This follows the tus protocol, but uses different headers for
        transporting the filename and filetype. While the tus protocol
        defines a `Upload-Metadata` header, what it can contain is not
        specified. It requires custom negotiation between server and
        client, so we can as well use different headers that are
        easier to read and write:

        - `Sharry-File-Name` specifies the filename (percent-encoded)
        - `Sharry-File-Type` specifies the content type
        - `Sharry-File-Length` can be used to specifiy the total
          length in bytes. If not found `Upload-Length` is used.

        The total length must be specified, name and content type are
        optional.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        upload_length : int

        sharry_file_name : typing.Optional[str]

        sharry_file_type : typing.Optional[str]

        sharry_file_length : typing.Optional[int]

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares_upload.sec_upload_id_files_tus_post(
                id="id",
                upload_length=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_upload_id_files_tus_post(
            id,
            upload_length=upload_length,
            sharry_file_name=sharry_file_name,
            sharry_file_type=sharry_file_type,
            sharry_file_length=sharry_file_length,
            request_options=request_options,
        )
        return _response.data

    async def sec_upload_id_files_tus_fid_patch(
        self, id: str, fid: str, *, upload_offset: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Endpoint for receiving the binary data belonging to a file.
        The file must have been created before using a POST request to
        the parent path url.

        The `Upload-Offset` header must be specified, it may be set to
        `0`.

        You may also use the `POST` method instead.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

        Parameters
        ----------
        id : str
            A share identifier

        fid : str
            A file identifier

        upload_offset : int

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
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares_upload.sec_upload_id_files_tus_fid_patch(
                id="id",
                fid="fid",
                upload_offset=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_upload_id_files_tus_fid_patch(
            id, fid, upload_offset=upload_offset, request_options=request_options
        )
        return _response.data

    async def sec_upload_id_files_tus_fid_head(
        self, id: str, fid: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Returns the upload status of the file. Returns the total
        expected length and the number of bytes that have really been
        saved. This is used by clients to determine the next
        `Upload-Offset` to use.

        Please see the
        [protocol](https://tus.io/protocols/resumable-upload.html)
        specification for more details.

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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            sharry_alias="YOUR_SHARRY_ALIAS",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.shares_upload.sec_upload_id_files_tus_fid_head(
                id="id",
                fid="fid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.sec_upload_id_files_tus_fid_head(id, fid, request_options=request_options)
        return _response.headers
