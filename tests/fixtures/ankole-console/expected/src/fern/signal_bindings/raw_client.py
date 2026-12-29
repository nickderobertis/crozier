

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.conflict_error import ConflictError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..errors.service_unavailable_error import ServiceUnavailableError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.console_api_error_envelope import ConsoleApiErrorEnvelope
from ..types.json_value import JsonValue
from ..types.signal_adapter_list_response import SignalAdapterListResponse
from ..types.signal_binding_detail_response import SignalBindingDetailResponse
from ..types.signal_binding_list_response import SignalBindingListResponse
from ..types.signal_binding_response import SignalBindingResponse
from ..types.signal_channel_standing_orders_response import SignalChannelStandingOrdersResponse
from ..types.signal_delivery_requeue_response import SignalDeliveryRequeueResponse
from .types.signal_binding_update_request_group_message_mode import SignalBindingUpdateRequestGroupMessageMode
from .types.signal_binding_update_request_unmatched_sender_policy import SignalBindingUpdateRequestUnmatchedSenderPolicy
from .types.signal_binding_write_request_group_message_mode import SignalBindingWriteRequestGroupMessageMode
from .types.signal_binding_write_request_unmatched_sender_policy import SignalBindingWriteRequestUnmatchedSenderPolicy
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSignalBindingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def ankole_web_signal_binding_controller_show_channel_standing_orders(
        self, channel_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalChannelStandingOrdersResponse]:
        """
        Parameters
        ----------
        channel_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalChannelStandingOrdersResponse]
            Standing orders
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-channels/{encode_path_param(channel_id)}/standing-orders",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalChannelStandingOrdersResponse,
                    parse_obj_as(
                        type_=SignalChannelStandingOrdersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_put_channel_standing_orders(
        self, channel_id: str, *, orders: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalChannelStandingOrdersResponse]:
        """
        Parameters
        ----------
        channel_id : str


        orders : str
            Full replacement standing-orders text; empty clears them.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalChannelStandingOrdersResponse]
            Standing orders
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/signal-channels/{encode_path_param(channel_id)}/standing-orders",
            method="PUT",
            json={
                "orders": orders,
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
                    SignalChannelStandingOrdersResponse,
                    parse_obj_as(
                        type_=SignalChannelStandingOrdersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_index(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalBindingListResponse]:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalBindingListResponse]
            Signal bindings
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/signal-bindings",
            method="GET",
            params={
                "agent": agent,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalBindingListResponse,
                    parse_obj_as(
                        type_=SignalBindingListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_adapters(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalAdapterListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalAdapterListResponse]
            Signal adapters
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v1/signal-adapters",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalAdapterListResponse,
                    parse_obj_as(
                        type_=SignalAdapterListResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_show(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalBindingDetailResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalBindingDetailResponse]
            Signal binding
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(binding_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalBindingDetailResponse,
                    parse_obj_as(
                        type_=SignalBindingDetailResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_delete(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SignalBindingResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalBindingResponse]
            Signal binding
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(binding_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalBindingResponse,
                    parse_obj_as(
                        type_=SignalBindingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_update_binding(
        self,
        agent_uid: str,
        binding_name: str,
        *,
        target_agent_uid: str,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingUpdateRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SignalBindingResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        target_agent_uid : str

        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingUpdateRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalBindingResponse]
            Signal binding
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(binding_name)}",
            method="PATCH",
            json={
                "config": config,
                "group_message_mode": group_message_mode,
                "target_agent_uid": target_agent_uid,
                "unmatched_sender_policy": unmatched_sender_policy,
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
                    SignalBindingResponse,
                    parse_obj_as(
                        type_=SignalBindingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_put_binding(
        self,
        agent_uid: str,
        adapter_id: str,
        binding_name: str,
        *,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingWriteRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SignalBindingResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        adapter_id : str


        binding_name : str


        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingWriteRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalBindingResponse]
            Signal binding
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(adapter_id)}/{encode_path_param(binding_name)}",
            method="PUT",
            json={
                "config": config,
                "group_message_mode": group_message_mode,
                "unmatched_sender_policy": unmatched_sender_policy,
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
                    SignalBindingResponse,
                    parse_obj_as(
                        type_=SignalBindingResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def ankole_web_signal_binding_controller_requeue_delivery(
        self,
        agent_uid: str,
        *,
        binding_name: str,
        outbound_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SignalDeliveryRequeueResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str

        outbound_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SignalDeliveryRequeueResponse]
            Delivery requeued
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-deliveries/requeue",
            method="POST",
            json={
                "binding_name": binding_name,
                "outbound_key": outbound_key,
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
                    SignalDeliveryRequeueResponse,
                    parse_obj_as(
                        type_=SignalDeliveryRequeueResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawSignalBindingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def ankole_web_signal_binding_controller_show_channel_standing_orders(
        self, channel_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalChannelStandingOrdersResponse]:
        """
        Parameters
        ----------
        channel_id : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalChannelStandingOrdersResponse]
            Standing orders
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-channels/{encode_path_param(channel_id)}/standing-orders",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalChannelStandingOrdersResponse,
                    parse_obj_as(
                        type_=SignalChannelStandingOrdersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_put_channel_standing_orders(
        self, channel_id: str, *, orders: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalChannelStandingOrdersResponse]:
        """
        Parameters
        ----------
        channel_id : str


        orders : str
            Full replacement standing-orders text; empty clears them.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalChannelStandingOrdersResponse]
            Standing orders
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/signal-channels/{encode_path_param(channel_id)}/standing-orders",
            method="PUT",
            json={
                "orders": orders,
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
                    SignalChannelStandingOrdersResponse,
                    parse_obj_as(
                        type_=SignalChannelStandingOrdersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_index(
        self, *, agent: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalBindingListResponse]:
        """
        Parameters
        ----------
        agent : typing.Optional[str]


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalBindingListResponse]
            Signal bindings
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/signal-bindings",
            method="GET",
            params={
                "agent": agent,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalBindingListResponse,
                    parse_obj_as(
                        type_=SignalBindingListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_adapters(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalAdapterListResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalAdapterListResponse]
            Signal adapters
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v1/signal-adapters",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalAdapterListResponse,
                    parse_obj_as(
                        type_=SignalAdapterListResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_show(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalBindingDetailResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalBindingDetailResponse]
            Signal binding
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(binding_name)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalBindingDetailResponse,
                    parse_obj_as(
                        type_=SignalBindingDetailResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_delete(
        self, agent_uid: str, binding_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SignalBindingResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalBindingResponse]
            Signal binding
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(binding_name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SignalBindingResponse,
                    parse_obj_as(
                        type_=SignalBindingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_update_binding(
        self,
        agent_uid: str,
        binding_name: str,
        *,
        target_agent_uid: str,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingUpdateRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SignalBindingResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str


        target_agent_uid : str

        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingUpdateRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingUpdateRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalBindingResponse]
            Signal binding
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(binding_name)}",
            method="PATCH",
            json={
                "config": config,
                "group_message_mode": group_message_mode,
                "target_agent_uid": target_agent_uid,
                "unmatched_sender_policy": unmatched_sender_policy,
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
                    SignalBindingResponse,
                    parse_obj_as(
                        type_=SignalBindingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_put_binding(
        self,
        agent_uid: str,
        adapter_id: str,
        binding_name: str,
        *,
        config: typing.Optional[JsonValue] = OMIT,
        group_message_mode: typing.Optional[SignalBindingWriteRequestGroupMessageMode] = OMIT,
        unmatched_sender_policy: typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SignalBindingResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        adapter_id : str


        binding_name : str


        config : typing.Optional[JsonValue]

        group_message_mode : typing.Optional[SignalBindingWriteRequestGroupMessageMode]

        unmatched_sender_policy : typing.Optional[SignalBindingWriteRequestUnmatchedSenderPolicy]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalBindingResponse]
            Signal binding
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-bindings/{encode_path_param(adapter_id)}/{encode_path_param(binding_name)}",
            method="PUT",
            json={
                "config": config,
                "group_message_mode": group_message_mode,
                "unmatched_sender_policy": unmatched_sender_policy,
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
                    SignalBindingResponse,
                    parse_obj_as(
                        type_=SignalBindingResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 503:
                raise ServiceUnavailableError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def ankole_web_signal_binding_controller_requeue_delivery(
        self,
        agent_uid: str,
        *,
        binding_name: str,
        outbound_key: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SignalDeliveryRequeueResponse]:
        """
        Parameters
        ----------
        agent_uid : str


        binding_name : str

        outbound_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SignalDeliveryRequeueResponse]
            Delivery requeued
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v1/agents/{encode_path_param(agent_uid)}/signal-deliveries/requeue",
            method="POST",
            json={
                "binding_name": binding_name,
                "outbound_key": outbound_key,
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
                    SignalDeliveryRequeueResponse,
                    parse_obj_as(
                        type_=SignalDeliveryRequeueResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 409:
                raise ConflictError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ConsoleApiErrorEnvelope,
                        parse_obj_as(
                            type_=ConsoleApiErrorEnvelope,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
