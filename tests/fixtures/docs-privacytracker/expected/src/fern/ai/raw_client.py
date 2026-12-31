

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_ai_debug_log_response import GetApiAiDebugLogResponse
from .types.post_api_ai_models_request_provider import PostApiAiModelsRequestProvider
from .types.post_api_ai_models_response import PostApiAiModelsResponse
from .types.post_api_ai_test_request_provider import PostApiAiTestRequestProvider
from .types.post_api_ai_test_response import PostApiAiTestResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAiClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def test_an_ai_provider_configuration(
        self,
        *,
        provider: PostApiAiTestRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiAiTestResponse]:
        """
        Parameters
        ----------
        provider : PostApiAiTestRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        model : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiAiTestResponse]
            Test result.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/ai/test",
            method="POST",
            json={
                "provider": provider,
                "baseUrl": base_url,
                "apiKey": api_key,
                "model": model,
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
                    PostApiAiTestResponse,
                    parse_obj_as(
                        type_=PostApiAiTestResponse,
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

    def fetch_available_models_from_a_provider(
        self,
        *,
        provider: PostApiAiModelsRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PostApiAiModelsResponse]:
        """
        Parameters
        ----------
        provider : PostApiAiModelsRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostApiAiModelsResponse]
            Available models.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/ai/models",
            method="POST",
            json={
                "provider": provider,
                "baseUrl": base_url,
                "apiKey": api_key,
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
                    PostApiAiModelsResponse,
                    parse_obj_as(
                        type_=PostApiAiModelsResponse,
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

    def read_ai_debug_log_entries(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiAiDebugLogResponse]:
        """
        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/ai/debug-log` is one of
        the proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiAiDebugLogResponse]
            Debug log rows newest first.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/ai/debug-log",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAiDebugLogResponse,
                    parse_obj_as(
                        type_=GetApiAiDebugLogResponse,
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

    def clear_the_ai_debug_log(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/ai/debug-log",
            method="DELETE",
            request_options=request_options,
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


class AsyncRawAiClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def test_an_ai_provider_configuration(
        self,
        *,
        provider: PostApiAiTestRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        model: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiAiTestResponse]:
        """
        Parameters
        ----------
        provider : PostApiAiTestRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        model : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiAiTestResponse]
            Test result.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/ai/test",
            method="POST",
            json={
                "provider": provider,
                "baseUrl": base_url,
                "apiKey": api_key,
                "model": model,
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
                    PostApiAiTestResponse,
                    parse_obj_as(
                        type_=PostApiAiTestResponse,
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

    async def fetch_available_models_from_a_provider(
        self,
        *,
        provider: PostApiAiModelsRequestProvider,
        base_url: typing.Optional[str] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PostApiAiModelsResponse]:
        """
        Parameters
        ----------
        provider : PostApiAiModelsRequestProvider

        base_url : typing.Optional[str]

        api_key : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostApiAiModelsResponse]
            Available models.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/ai/models",
            method="POST",
            json={
                "provider": provider,
                "baseUrl": base_url,
                "apiKey": api_key,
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
                    PostApiAiModelsResponse,
                    parse_obj_as(
                        type_=PostApiAiModelsResponse,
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

    async def read_ai_debug_log_entries(
        self, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiAiDebugLogResponse]:
        """
        This read requires the admin token whenever `AUDITOR_ADMIN_TOKEN` is
        set OR the instance is network-exposed. `/api/ai/debug-log` is one of
        the proxy's gated read prefixes, and this handler additionally checks
        `adminTokenConfigured() || isNetworkExposed()` — so a loopback-only
        install with a token configured still gets a 401.

        Parameters
        ----------
        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiAiDebugLogResponse]
            Debug log rows newest first.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/ai/debug-log",
            method="GET",
            params={
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiAiDebugLogResponse,
                    parse_obj_as(
                        type_=GetApiAiDebugLogResponse,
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

    async def clear_the_ai_debug_log(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/ai/debug-log",
            method="DELETE",
            request_options=request_options,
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
