

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from .types.get_api_v2namespaces_namespace_metrics_instance_response import (
    GetApiV2NamespacesNamespaceMetricsInstanceResponse,
)
from pydantic import ValidationError


class RawMetricsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def gets_all_notifications_in_a_namespace(
        self, namespace: str, *, workflow_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetApiV2NamespacesNamespaceMetricsInstanceResponse]:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : str
            Defined which workflow the instances will be related to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiV2NamespacesNamespaceMetricsInstanceResponse]
            Workflow instance metrics.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/metrics/instance",
            method="GET",
            params={
                "workflowPath": workflow_path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceMetricsInstanceResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceMetricsInstanceResponse,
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


class AsyncRawMetricsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def gets_all_notifications_in_a_namespace(
        self, namespace: str, *, workflow_path: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetApiV2NamespacesNamespaceMetricsInstanceResponse]:
        """
        Parameters
        ----------
        namespace : str

        workflow_path : str
            Defined which workflow the instances will be related to.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiV2NamespacesNamespaceMetricsInstanceResponse]
            Workflow instance metrics.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/namespaces/{encode_path_param(namespace)}/metrics/instance",
            method="GET",
            params={
                "workflowPath": workflow_path,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiV2NamespacesNamespaceMetricsInstanceResponse,
                    parse_obj_as(
                        type_=GetApiV2NamespacesNamespaceMetricsInstanceResponse,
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
