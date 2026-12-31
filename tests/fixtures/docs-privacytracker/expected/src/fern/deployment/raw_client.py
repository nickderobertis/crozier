

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.deployment_diagnostics import DeploymentDiagnostics
from pydantic import ValidationError


class RawDeploymentClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def safe_deployment_diagnostics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeploymentDiagnostics]:
        """
        Self-host-friendly summary suitable for the Settings page or a support
        bundle. Never includes annotations, AI keys, or app names.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DeploymentDiagnostics]
            Diagnostics payload.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/deployment/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeploymentDiagnostics,
                    parse_obj_as(
                        type_=DeploymentDiagnostics,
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

    def copy_paste_safe_support_bundle(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Same shape as `/api/deployment/diagnostics` but framed as a single
        copy/paste blob suitable for pasting into a GitHub issue.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            Plain-text bundle.
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/deployment/support-bundle",
            method="GET",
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


class AsyncRawDeploymentClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def safe_deployment_diagnostics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeploymentDiagnostics]:
        """
        Self-host-friendly summary suitable for the Settings page or a support
        bundle. Never includes annotations, AI keys, or app names.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DeploymentDiagnostics]
            Diagnostics payload.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/deployment/diagnostics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeploymentDiagnostics,
                    parse_obj_as(
                        type_=DeploymentDiagnostics,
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

    async def copy_paste_safe_support_bundle(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Same shape as `/api/deployment/diagnostics` but framed as a single
        copy/paste blob suitable for pasting into a GitHub issue.

        On a network-exposed instance this read requires the admin token —
        `/api/deployment/` is one of the gated read prefixes.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            Plain-text bundle.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/deployment/support-bundle",
            method="GET",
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
