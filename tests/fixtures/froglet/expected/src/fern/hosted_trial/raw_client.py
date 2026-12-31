

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_hosted_trial_preflight_response import GetHostedTrialPreflightResponse
from pydantic import ValidationError


class RawHostedTrialClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_hosted_trial_preflight(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetHostedTrialPreflightResponse]:
        """
        Returns the client capabilities, authorized scope, and demo-service boundary required to run the public hosted proof. This endpoint is intended for LLM and MCP clients before they mint a session token. It does not require a session bearer token, but public origin deployments may gate it behind the hosted-trial worker/origin secret.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetHostedTrialPreflightResponse]
            Hosted trial preflight metadata.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/preflight",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHostedTrialPreflightResponse,
                    parse_obj_as(
                        type_=GetHostedTrialPreflightResponse,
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


class AsyncRawHostedTrialClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_hosted_trial_preflight(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetHostedTrialPreflightResponse]:
        """
        Returns the client capabilities, authorized scope, and demo-service boundary required to run the public hosted proof. This endpoint is intended for LLM and MCP clients before they mint a session token. It does not require a session bearer token, but public origin deployments may gate it behind the hosted-trial worker/origin secret.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetHostedTrialPreflightResponse]
            Hosted trial preflight metadata.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/preflight",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetHostedTrialPreflightResponse,
                    parse_obj_as(
                        type_=GetHostedTrialPreflightResponse,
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
