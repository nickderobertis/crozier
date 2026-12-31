

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from .types.configuration_endpoints_item import ConfigurationEndpointsItem
from .types.configuration_sources_item import ConfigurationSourcesItem
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDeclarativeClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def sync_declarative_configuration(
        self,
        ws_id: str,
        *,
        endpoints: typing.Optional[typing.Sequence[ConfigurationEndpointsItem]] = OMIT,
        sources: typing.Optional[typing.Sequence[ConfigurationSourcesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        endpoints : typing.Optional[typing.Sequence[ConfigurationEndpointsItem]]

        sources : typing.Optional[typing.Sequence[ConfigurationSourcesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/config/sync",
            method="POST",
            json={
                "endpoints": convert_and_respect_annotation_metadata(
                    object_=endpoints, annotation=typing.Sequence[ConfigurationEndpointsItem], direction="write"
                ),
                "sources": convert_and_respect_annotation_metadata(
                    object_=sources, annotation=typing.Sequence[ConfigurationSourcesItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def dump_declarative_configuration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/config/dump",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=_response.text)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawDeclarativeClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def sync_declarative_configuration(
        self,
        ws_id: str,
        *,
        endpoints: typing.Optional[typing.Sequence[ConfigurationEndpointsItem]] = OMIT,
        sources: typing.Optional[typing.Sequence[ConfigurationSourcesItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        endpoints : typing.Optional[typing.Sequence[ConfigurationEndpointsItem]]

        sources : typing.Optional[typing.Sequence[ConfigurationSourcesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/config/sync",
            method="POST",
            json={
                "endpoints": convert_and_respect_annotation_metadata(
                    object_=endpoints, annotation=typing.Sequence[ConfigurationEndpointsItem], direction="write"
                ),
                "sources": convert_and_respect_annotation_metadata(
                    object_=sources, annotation=typing.Sequence[ConfigurationSourcesItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def dump_declarative_configuration(
        self, ws_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Parameters
        ----------
        ws_id : str
            The workspace id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"workspaces/{encode_path_param(ws_id)}/config/dump",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=_response.text)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
