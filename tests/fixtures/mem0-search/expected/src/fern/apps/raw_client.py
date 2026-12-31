

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.create_app import CreateApp
from ..types.create_app_metadata import CreateAppMetadata
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAppsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create(
        self,
        *,
        app_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateAppMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateApp]:
        """
        Create a new App.

        Parameters
        ----------
        app_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateAppMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateApp]

        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/apps/",
            method="POST",
            json={
                "app_id": app_id,
                "name": name,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=CreateAppMetadata, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateApp,
                    parse_obj_as(
                        type_=CreateApp,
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


class AsyncRawAppsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create(
        self,
        *,
        app_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateAppMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateApp]:
        """
        Create a new App.

        Parameters
        ----------
        app_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateAppMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateApp]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/apps/",
            method="POST",
            json={
                "app_id": app_id,
                "name": name,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=CreateAppMetadata, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateApp,
                    parse_obj_as(
                        type_=CreateApp,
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
