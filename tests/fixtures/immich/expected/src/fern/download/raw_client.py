

import contextlib
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.download_response_dto import DownloadResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDownloadClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.contextmanager
    def archive(
        self,
        *,
        asset_ids: typing.Sequence[str],
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        archive_name: typing.Optional[str] = OMIT,
        edited: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Download a ZIP archive containing the specified assets. The assets must have been previously requested via the "getDownloadInfo" endpoint.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        key : typing.Optional[str]

        slug : typing.Optional[str]

        archive_name : typing.Optional[str]
            The name of the archive to download, without extension

        edited : typing.Optional[bool]
            Download edited asset if available

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]

        """
        with self._client_wrapper.httpx_client.stream(
            "download/archive",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "archiveName": archive_name,
                "assetIds": asset_ids,
                "edited": edited,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def get_download_info(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        album_id: typing.Optional[str] = OMIT,
        archive_size: typing.Optional[int] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DownloadResponseDto]:
        """
        Retrieve information about how to request a download for the specified assets or album. The response includes groups of assets that can be downloaded together.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        album_id : typing.Optional[str]
            Album ID to download

        archive_size : typing.Optional[int]
            Archive size limit in bytes

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to download

        user_id : typing.Optional[str]
            User ID to download assets from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DownloadResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "download/info",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "albumId": album_id,
                "archiveSize": archive_size,
                "assetIds": asset_ids,
                "userId": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadResponseDto,
                    parse_obj_as(
                        type_=DownloadResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawDownloadClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    @contextlib.asynccontextmanager
    async def archive(
        self,
        *,
        asset_ids: typing.Sequence[str],
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        archive_name: typing.Optional[str] = OMIT,
        edited: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Download a ZIP archive containing the specified assets. The assets must have been previously requested via the "getDownloadInfo" endpoint.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        key : typing.Optional[str]

        slug : typing.Optional[str]

        archive_name : typing.Optional[str]
            The name of the archive to download, without extension

        edited : typing.Optional[bool]
            Download edited asset if available

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]

        """
        async with self._client_wrapper.httpx_client.stream(
            "download/archive",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "archiveName": archive_name,
                "assetIds": asset_ids,
                "edited": edited,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def get_download_info(
        self,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        album_id: typing.Optional[str] = OMIT,
        archive_size: typing.Optional[int] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DownloadResponseDto]:
        """
        Retrieve information about how to request a download for the specified assets or album. The response includes groups of assets that can be downloaded together.

        Parameters
        ----------
        key : typing.Optional[str]

        slug : typing.Optional[str]

        album_id : typing.Optional[str]
            Album ID to download

        archive_size : typing.Optional[int]
            Archive size limit in bytes

        asset_ids : typing.Optional[typing.Sequence[str]]
            Asset IDs to download

        user_id : typing.Optional[str]
            User ID to download assets from

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DownloadResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "download/info",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            json={
                "albumId": album_id,
                "archiveSize": archive_size,
                "assetIds": asset_ids,
                "userId": user_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DownloadResponseDto,
                    parse_obj_as(
                        type_=DownloadResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
