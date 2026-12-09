

import datetime as dt
import json
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.upload_asset_response import UploadAssetResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def upload_asset(
        self,
        *,
        asset_data: core.File,
        file_created_at: dt.datetime,
        file_modified_at: dt.datetime,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UploadAssetResponse]:
        """
        Parameters
        ----------
        asset_data : core.File
            See core.File for more documentation

        file_created_at : dt.datetime

        file_modified_at : dt.datetime

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UploadAssetResponse]
            created
        """
        _response = self._client_wrapper.httpx_client.request(
            "assets",
            method="POST",
            data={
                "fileCreatedAt": json.dumps(jsonable_encoder(file_created_at)),
                "fileModifiedAt": json.dumps(jsonable_encoder(file_modified_at)),
            },
            files={
                "assetData": asset_data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadAssetResponse,
                    parse_obj_as(
                        type_=UploadAssetResponse,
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


class AsyncRawAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def upload_asset(
        self,
        *,
        asset_data: core.File,
        file_created_at: dt.datetime,
        file_modified_at: dt.datetime,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UploadAssetResponse]:
        """
        Parameters
        ----------
        asset_data : core.File
            See core.File for more documentation

        file_created_at : dt.datetime

        file_modified_at : dt.datetime

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UploadAssetResponse]
            created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets",
            method="POST",
            data={
                "fileCreatedAt": json.dumps(jsonable_encoder(file_created_at)),
                "fileModifiedAt": json.dumps(jsonable_encoder(file_modified_at)),
            },
            files={
                "assetData": asset_data,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UploadAssetResponse,
                    parse_obj_as(
                        type_=UploadAssetResponse,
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
