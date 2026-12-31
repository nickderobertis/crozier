

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.create_run import CreateRun
from ..types.create_run_metadata import CreateRunMetadata
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRunsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create(
        self,
        *,
        run_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateRunMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateRun]:
        """
        Create a new Agent Run.

        Parameters
        ----------
        run_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateRunMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateRun]

        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/runs/",
            method="POST",
            json={
                "run_id": run_id,
                "name": name,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=CreateRunMetadata, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateRun,
                    parse_obj_as(
                        type_=CreateRun,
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


class AsyncRawRunsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create(
        self,
        *,
        run_id: str,
        name: typing.Optional[str] = OMIT,
        metadata: typing.Optional[CreateRunMetadata] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateRun]:
        """
        Create a new Agent Run.

        Parameters
        ----------
        run_id : str

        name : typing.Optional[str]

        metadata : typing.Optional[CreateRunMetadata]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateRun]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/runs/",
            method="POST",
            json={
                "run_id": run_id,
                "name": name,
                "metadata": convert_and_respect_annotation_metadata(
                    object_=metadata, annotation=CreateRunMetadata, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateRun,
                    parse_obj_as(
                        type_=CreateRun,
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
