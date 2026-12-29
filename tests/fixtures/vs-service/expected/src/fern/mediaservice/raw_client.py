

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.media_v1create_upload_urls_response import MediaV1CreateUploadUrlsResponse
from ..types.media_v1upload_purpose import MediaV1UploadPurpose
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawMediaserviceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def createuploadurls(
        self,
        *,
        purpose: MediaV1UploadPurpose,
        count: typing.Optional[int] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MediaV1CreateUploadUrlsResponse]:
        """
        Returns N presigned POST targets for uploading images.

         The required scope depends on the purpose (see the server-side per-purpose config).

         Errors:
           - INVALID_ARGUMENT (400): unknown purpose, count out of [1,20], or unsupported content_type
           - UNAUTHENTICATED (401)
           - PERMISSION_DENIED (403)
           - INTERNAL (500)

        Parameters
        ----------
        purpose : MediaV1UploadPurpose
            Must be a defined purpose other than UNSPECIFIED.

        count : typing.Optional[int]
            Number of presigned targets to issue. Allowed range: [1, 20].

        content_type : typing.Optional[str]
            Optional. MIME type of the uploaded file; must be in the list allowed for
             the purpose. Empty → any image/* is allowed and the object gets a .webp extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[MediaV1CreateUploadUrlsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/media/upload-urls",
            method="POST",
            json={
                "purpose": purpose,
                "count": count,
                "content_type": content_type,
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
                    MediaV1CreateUploadUrlsResponse,
                    parse_obj_as(
                        type_=MediaV1CreateUploadUrlsResponse,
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


class AsyncRawMediaserviceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def createuploadurls(
        self,
        *,
        purpose: MediaV1UploadPurpose,
        count: typing.Optional[int] = OMIT,
        content_type: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MediaV1CreateUploadUrlsResponse]:
        """
        Returns N presigned POST targets for uploading images.

         The required scope depends on the purpose (see the server-side per-purpose config).

         Errors:
           - INVALID_ARGUMENT (400): unknown purpose, count out of [1,20], or unsupported content_type
           - UNAUTHENTICATED (401)
           - PERMISSION_DENIED (403)
           - INTERNAL (500)

        Parameters
        ----------
        purpose : MediaV1UploadPurpose
            Must be a defined purpose other than UNSPECIFIED.

        count : typing.Optional[int]
            Number of presigned targets to issue. Allowed range: [1, 20].

        content_type : typing.Optional[str]
            Optional. MIME type of the uploaded file; must be in the list allowed for
             the purpose. Empty → any image/* is allowed and the object gets a .webp extension.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[MediaV1CreateUploadUrlsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/media/upload-urls",
            method="POST",
            json={
                "purpose": purpose,
                "count": count,
                "content_type": content_type,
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
                    MediaV1CreateUploadUrlsResponse,
                    parse_obj_as(
                        type_=MediaV1CreateUploadUrlsResponse,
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
