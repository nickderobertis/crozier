

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.null_data_response import NullDataResponse
from ..types.portfolio_asset_complete_response import PortfolioAssetCompleteResponse
from ..types.portfolio_asset_upload_response import PortfolioAssetUploadResponse
from .types.portfolio_asset_upload_request_kind import PortfolioAssetUploadRequestKind
from .types.portfolio_asset_upload_request_mime_type import PortfolioAssetUploadRequestMimeType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPortfolioAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_portfolio_asset_upload_url(
        self,
        *,
        kind: PortfolioAssetUploadRequestKind,
        mime_type: PortfolioAssetUploadRequestMimeType,
        size_bytes: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PortfolioAssetUploadResponse]:
        """
        Issues a presigned Cloudflare R2 PUT URL (10-minute expiry) for a JPG, PNG, or WebP image up
        to 5MB. Upload the file directly to `uploadUrl` with a matching Content-Type/Content-Length,
        then call `POST /portfolio-assets/complete` to verify and activate it. Session-authenticated
        only.

        Parameters
        ----------
        kind : PortfolioAssetUploadRequestKind

        mime_type : PortfolioAssetUploadRequestMimeType

        size_bytes : int
            Must be greater than 0 and no more than 5 MB.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioAssetUploadResponse]
            Upload URL created successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolio-assets/upload-url",
            method="POST",
            json={
                "kind": kind,
                "mimeType": mime_type,
                "sizeBytes": size_bytes,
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
                    PortfolioAssetUploadResponse,
                    parse_obj_as(
                        type_=PortfolioAssetUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def complete_portfolio_asset_upload(
        self,
        *,
        asset_id: str,
        checksum: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PortfolioAssetCompleteResponse]:
        """
        Verifies an uploaded asset with a server-side HEAD request against R2 (confirming size,
        content type, and optional checksum match what was declared) and marks it `READY` so it can
        be referenced from a portfolio. Session-authenticated only.

        Parameters
        ----------
        asset_id : str

        checksum : typing.Optional[str]
            Optional ETag to verify against the uploaded object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PortfolioAssetCompleteResponse]
            Asset completed successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/portfolio-assets/complete",
            method="POST",
            json={
                "assetId": asset_id,
                "checksum": checksum,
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
                    PortfolioAssetCompleteResponse,
                    parse_obj_as(
                        type_=PortfolioAssetCompleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_portfolio_asset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[NullDataResponse]:
        """
        Deletes the R2 object and its metadata row. `data` is `null` on success.
        Session-authenticated only.

        This does not rewrite any portfolio that still references the asset — remove the reference
        and save the draft first, or publishing will fail with `400`.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[NullDataResponse]
            Asset deleted successfully
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/portfolio-assets/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawPortfolioAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_portfolio_asset_upload_url(
        self,
        *,
        kind: PortfolioAssetUploadRequestKind,
        mime_type: PortfolioAssetUploadRequestMimeType,
        size_bytes: int,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PortfolioAssetUploadResponse]:
        """
        Issues a presigned Cloudflare R2 PUT URL (10-minute expiry) for a JPG, PNG, or WebP image up
        to 5MB. Upload the file directly to `uploadUrl` with a matching Content-Type/Content-Length,
        then call `POST /portfolio-assets/complete` to verify and activate it. Session-authenticated
        only.

        Parameters
        ----------
        kind : PortfolioAssetUploadRequestKind

        mime_type : PortfolioAssetUploadRequestMimeType

        size_bytes : int
            Must be greater than 0 and no more than 5 MB.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioAssetUploadResponse]
            Upload URL created successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolio-assets/upload-url",
            method="POST",
            json={
                "kind": kind,
                "mimeType": mime_type,
                "sizeBytes": size_bytes,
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
                    PortfolioAssetUploadResponse,
                    parse_obj_as(
                        type_=PortfolioAssetUploadResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def complete_portfolio_asset_upload(
        self,
        *,
        asset_id: str,
        checksum: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PortfolioAssetCompleteResponse]:
        """
        Verifies an uploaded asset with a server-side HEAD request against R2 (confirming size,
        content type, and optional checksum match what was declared) and marks it `READY` so it can
        be referenced from a portfolio. Session-authenticated only.

        Parameters
        ----------
        asset_id : str

        checksum : typing.Optional[str]
            Optional ETag to verify against the uploaded object.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PortfolioAssetCompleteResponse]
            Asset completed successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/portfolio-assets/complete",
            method="POST",
            json={
                "assetId": asset_id,
                "checksum": checksum,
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
                    PortfolioAssetCompleteResponse,
                    parse_obj_as(
                        type_=PortfolioAssetCompleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_portfolio_asset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[NullDataResponse]:
        """
        Deletes the R2 object and its metadata row. `data` is `null` on success.
        Session-authenticated only.

        This does not rewrite any portfolio that still references the asset — remove the reference
        and save the draft first, or publishing will fail with `400`.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[NullDataResponse]
            Asset deleted successfully
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/portfolio-assets/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    NullDataResponse,
                    parse_obj_as(
                        type_=NullDataResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
