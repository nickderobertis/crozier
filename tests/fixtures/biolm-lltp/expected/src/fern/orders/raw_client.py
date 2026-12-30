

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
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.biosecurity_block import BiosecurityBlock
from ..types.cancel_ack import CancelAck
from ..types.fulfillment_ack import FulfillmentAck
from ..types.fulfillment_envelope_message_type import FulfillmentEnvelopeMessageType
from ..types.lineage import Lineage
from ..types.lltp_version import LltpVersion
from ..types.message_id import MessageId
from ..types.order_envelope_message_type import OrderEnvelopeMessageType
from ..types.order_id import OrderId
from ..types.order_status_response import OrderStatusResponse
from ..types.order_summary import OrderSummary
from ..types.participant import Participant
from ..types.requirement_id import RequirementId
from ..types.requirement_instance import RequirementInstance
from ..types.service_id import ServiceId
from ..types.timestamp import Timestamp
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOrdersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def submit_order(
        self,
        *,
        message_type: OrderEnvelopeMessageType,
        service_id: ServiceId,
        requirements: typing.Sequence[RequirementInstance],
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrderSummary]:
        """
        Parameters
        ----------
        message_type : OrderEnvelopeMessageType

        service_id : ServiceId

        requirements : typing.Sequence[RequirementInstance]

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrderSummary]
            Order accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            ".lltp/orders",
            method="POST",
            json={
                "message_type": message_type,
                "service_id": service_id,
                "requirements": convert_and_respect_annotation_metadata(
                    object_=requirements, annotation=typing.Sequence[RequirementInstance], direction="write"
                ),
                "payload": payload,
                "lltp_version": lltp_version,
                "message_id": message_id,
                "order_id": order_id,
                "timestamp": timestamp,
                "sender": convert_and_respect_annotation_metadata(
                    object_=sender, annotation=Participant, direction="write"
                ),
                "recipient": convert_and_respect_annotation_metadata(
                    object_=recipient, annotation=Participant, direction="write"
                ),
                "biosecurity": convert_and_respect_annotation_metadata(
                    object_=biosecurity, annotation=BiosecurityBlock, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=Lineage, direction="write"
                ),
                "signature": signature,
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
                    OrderSummary,
                    parse_obj_as(
                        type_=OrderSummary,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def get_order(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrderSummary]:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrderSummary]
            Order record
        """
        _response = self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderSummary,
                    parse_obj_as(
                        type_=OrderSummary,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def get_order_status(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrderStatusResponse]:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrderStatusResponse]
            Current order status
        """
        _response = self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderStatusResponse,
                    parse_obj_as(
                        type_=OrderStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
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

    def fulfill_requirement(
        self,
        order_id_path_param: str,
        requirement_id_path_param: str,
        *,
        message_type: FulfillmentEnvelopeMessageType,
        requirement_id: RequirementId,
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FulfillmentAck]:
        """
        Parameters
        ----------
        order_id_path_param : str

        requirement_id_path_param : str

        message_type : FulfillmentEnvelopeMessageType

        requirement_id : RequirementId

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FulfillmentAck]
            Fulfillment accepted
        """
        _response = self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id_path_param)}/requirements/{encode_path_param(requirement_id_path_param)}",
            method="POST",
            json={
                "message_type": message_type,
                "requirement_id": requirement_id,
                "payload": payload,
                "lltp_version": lltp_version,
                "message_id": message_id,
                "order_id": order_id,
                "timestamp": timestamp,
                "sender": convert_and_respect_annotation_metadata(
                    object_=sender, annotation=Participant, direction="write"
                ),
                "recipient": convert_and_respect_annotation_metadata(
                    object_=recipient, annotation=Participant, direction="write"
                ),
                "biosecurity": convert_and_respect_annotation_metadata(
                    object_=biosecurity, annotation=BiosecurityBlock, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=Lineage, direction="write"
                ),
                "signature": signature,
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
                    FulfillmentAck,
                    parse_obj_as(
                        type_=FulfillmentAck,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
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

    def cancel_order(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelAck]:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CancelAck]
            Cancellation processed
        """
        _response = self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelAck,
                    parse_obj_as(
                        type_=CancelAck,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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


class AsyncRawOrdersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def submit_order(
        self,
        *,
        message_type: OrderEnvelopeMessageType,
        service_id: ServiceId,
        requirements: typing.Sequence[RequirementInstance],
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrderSummary]:
        """
        Parameters
        ----------
        message_type : OrderEnvelopeMessageType

        service_id : ServiceId

        requirements : typing.Sequence[RequirementInstance]

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrderSummary]
            Order accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            ".lltp/orders",
            method="POST",
            json={
                "message_type": message_type,
                "service_id": service_id,
                "requirements": convert_and_respect_annotation_metadata(
                    object_=requirements, annotation=typing.Sequence[RequirementInstance], direction="write"
                ),
                "payload": payload,
                "lltp_version": lltp_version,
                "message_id": message_id,
                "order_id": order_id,
                "timestamp": timestamp,
                "sender": convert_and_respect_annotation_metadata(
                    object_=sender, annotation=Participant, direction="write"
                ),
                "recipient": convert_and_respect_annotation_metadata(
                    object_=recipient, annotation=Participant, direction="write"
                ),
                "biosecurity": convert_and_respect_annotation_metadata(
                    object_=biosecurity, annotation=BiosecurityBlock, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=Lineage, direction="write"
                ),
                "signature": signature,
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
                    OrderSummary,
                    parse_obj_as(
                        type_=OrderSummary,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def get_order(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrderSummary]:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrderSummary]
            Order record
        """
        _response = await self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderSummary,
                    parse_obj_as(
                        type_=OrderSummary,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def get_order_status(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrderStatusResponse]:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrderStatusResponse]
            Current order status
        """
        _response = await self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderStatusResponse,
                    parse_obj_as(
                        type_=OrderStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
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

    async def fulfill_requirement(
        self,
        order_id_path_param: str,
        requirement_id_path_param: str,
        *,
        message_type: FulfillmentEnvelopeMessageType,
        requirement_id: RequirementId,
        payload: typing.Dict[str, typing.Any],
        lltp_version: LltpVersion,
        message_id: MessageId,
        order_id: OrderId,
        timestamp: Timestamp,
        sender: Participant,
        recipient: Participant,
        biosecurity: BiosecurityBlock,
        lineage: Lineage,
        signature: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FulfillmentAck]:
        """
        Parameters
        ----------
        order_id_path_param : str

        requirement_id_path_param : str

        message_type : FulfillmentEnvelopeMessageType

        requirement_id : RequirementId

        payload : typing.Dict[str, typing.Any]

        lltp_version : LltpVersion

        message_id : MessageId

        order_id : OrderId

        timestamp : Timestamp

        sender : Participant

        recipient : Participant

        biosecurity : BiosecurityBlock

        lineage : Lineage

        signature : typing.Optional[str]
            Detached JWS signature over canonicalized envelope (MUST for ORDER and RESULT)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FulfillmentAck]
            Fulfillment accepted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id_path_param)}/requirements/{encode_path_param(requirement_id_path_param)}",
            method="POST",
            json={
                "message_type": message_type,
                "requirement_id": requirement_id,
                "payload": payload,
                "lltp_version": lltp_version,
                "message_id": message_id,
                "order_id": order_id,
                "timestamp": timestamp,
                "sender": convert_and_respect_annotation_metadata(
                    object_=sender, annotation=Participant, direction="write"
                ),
                "recipient": convert_and_respect_annotation_metadata(
                    object_=recipient, annotation=Participant, direction="write"
                ),
                "biosecurity": convert_and_respect_annotation_metadata(
                    object_=biosecurity, annotation=BiosecurityBlock, direction="write"
                ),
                "lineage": convert_and_respect_annotation_metadata(
                    object_=lineage, annotation=Lineage, direction="write"
                ),
                "signature": signature,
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
                    FulfillmentAck,
                    parse_obj_as(
                        type_=FulfillmentAck,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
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

    async def cancel_order(
        self, order_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelAck]:
        """
        Parameters
        ----------
        order_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CancelAck]
            Cancellation processed
        """
        _response = await self._client_wrapper.httpx_client.request(
            f".lltp/orders/{encode_path_param(order_id)}/cancel",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelAck,
                    parse_obj_as(
                        type_=CancelAck,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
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
