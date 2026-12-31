

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.api_response import ApiResponse
from ..types.dfsp_state_status import DfspStateStatus
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawStatesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def upload_dfsp_states_status(
        self,
        dfsp_id: str,
        *,
        peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_ca: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_server_cert: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_ca: typing.Optional[DfspStateStatus] = OMIT,
        hub_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        endpoint_config: typing.Optional[DfspStateStatus] = OMIT,
        upload_peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ApiResponse]:
        """
        Upload status of DFSP states

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        peer_jws : typing.Optional[DfspStateStatus]

        dfsp_jws : typing.Optional[DfspStateStatus]

        dfsp_ca : typing.Optional[DfspStateStatus]

        dfsp_server_cert : typing.Optional[DfspStateStatus]

        dfsp_client_cert : typing.Optional[DfspStateStatus]

        hub_ca : typing.Optional[DfspStateStatus]

        hub_cert : typing.Optional[DfspStateStatus]

        hub_client_cert : typing.Optional[DfspStateStatus]

        endpoint_config : typing.Optional[DfspStateStatus]

        upload_peer_jws : typing.Optional[DfspStateStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ApiResponse]
            successful operation
        """
        _response = self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/states",
            method="POST",
            json={
                "PEER_JWS": convert_and_respect_annotation_metadata(
                    object_=peer_jws, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_JWS": convert_and_respect_annotation_metadata(
                    object_=dfsp_jws, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_CA": convert_and_respect_annotation_metadata(
                    object_=dfsp_ca, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_SERVER_CERT": convert_and_respect_annotation_metadata(
                    object_=dfsp_server_cert, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_CLIENT_CERT": convert_and_respect_annotation_metadata(
                    object_=dfsp_client_cert, annotation=DfspStateStatus, direction="write"
                ),
                "HUB_CA": convert_and_respect_annotation_metadata(
                    object_=hub_ca, annotation=DfspStateStatus, direction="write"
                ),
                "HUB_CERT": convert_and_respect_annotation_metadata(
                    object_=hub_cert, annotation=DfspStateStatus, direction="write"
                ),
                "HUB_CLIENT_CERT": convert_and_respect_annotation_metadata(
                    object_=hub_client_cert, annotation=DfspStateStatus, direction="write"
                ),
                "ENDPOINT_CONFIG": convert_and_respect_annotation_metadata(
                    object_=endpoint_config, annotation=DfspStateStatus, direction="write"
                ),
                "UPLOAD_PEER_JWS": convert_and_respect_annotation_metadata(
                    object_=upload_peer_jws, annotation=DfspStateStatus, direction="write"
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
                _data = typing.cast(
                    ApiResponse,
                    parse_obj_as(
                        type_=ApiResponse,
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


class AsyncRawStatesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def upload_dfsp_states_status(
        self,
        dfsp_id: str,
        *,
        peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_jws: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_ca: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_server_cert: typing.Optional[DfspStateStatus] = OMIT,
        dfsp_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_ca: typing.Optional[DfspStateStatus] = OMIT,
        hub_cert: typing.Optional[DfspStateStatus] = OMIT,
        hub_client_cert: typing.Optional[DfspStateStatus] = OMIT,
        endpoint_config: typing.Optional[DfspStateStatus] = OMIT,
        upload_peer_jws: typing.Optional[DfspStateStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ApiResponse]:
        """
        Upload status of DFSP states

        Parameters
        ----------
        dfsp_id : str
            DFSP id

        peer_jws : typing.Optional[DfspStateStatus]

        dfsp_jws : typing.Optional[DfspStateStatus]

        dfsp_ca : typing.Optional[DfspStateStatus]

        dfsp_server_cert : typing.Optional[DfspStateStatus]

        dfsp_client_cert : typing.Optional[DfspStateStatus]

        hub_ca : typing.Optional[DfspStateStatus]

        hub_cert : typing.Optional[DfspStateStatus]

        hub_client_cert : typing.Optional[DfspStateStatus]

        endpoint_config : typing.Optional[DfspStateStatus]

        upload_peer_jws : typing.Optional[DfspStateStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ApiResponse]
            successful operation
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"dfsps/{encode_path_param(dfsp_id)}/states",
            method="POST",
            json={
                "PEER_JWS": convert_and_respect_annotation_metadata(
                    object_=peer_jws, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_JWS": convert_and_respect_annotation_metadata(
                    object_=dfsp_jws, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_CA": convert_and_respect_annotation_metadata(
                    object_=dfsp_ca, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_SERVER_CERT": convert_and_respect_annotation_metadata(
                    object_=dfsp_server_cert, annotation=DfspStateStatus, direction="write"
                ),
                "DFSP_CLIENT_CERT": convert_and_respect_annotation_metadata(
                    object_=dfsp_client_cert, annotation=DfspStateStatus, direction="write"
                ),
                "HUB_CA": convert_and_respect_annotation_metadata(
                    object_=hub_ca, annotation=DfspStateStatus, direction="write"
                ),
                "HUB_CERT": convert_and_respect_annotation_metadata(
                    object_=hub_cert, annotation=DfspStateStatus, direction="write"
                ),
                "HUB_CLIENT_CERT": convert_and_respect_annotation_metadata(
                    object_=hub_client_cert, annotation=DfspStateStatus, direction="write"
                ),
                "ENDPOINT_CONFIG": convert_and_respect_annotation_metadata(
                    object_=endpoint_config, annotation=DfspStateStatus, direction="write"
                ),
                "UPLOAD_PEER_JWS": convert_and_respect_annotation_metadata(
                    object_=upload_peer_jws, annotation=DfspStateStatus, direction="write"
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
                _data = typing.cast(
                    ApiResponse,
                    parse_obj_as(
                        type_=ApiResponse,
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
