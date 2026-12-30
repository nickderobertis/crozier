

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..types.error import Error
from ..types.refund import Refund
from .types.create_refund_request_reason import CreateRefundRequestReason
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawRefundsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create_refund(
        self,
        *,
        charge_id: str,
        idempotency_key: typing.Optional[str] = None,
        amount: typing.Optional[int] = OMIT,
        reason: typing.Optional[CreateRefundRequestReason] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Refund]:
        """
        Creates a full or partial refund for a previously succeeded charge.

        - **Card refunds**: Processed within 5-10 business days
        - **ACH refunds**: Processed within 3-5 business days
        - **RTP refunds**: Not supported (use a new outbound payment instead)
        - **Wire refunds**: Manual process, contact support

        Parameters
        ----------
        charge_id : str
            ID of the charge to refund

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        amount : typing.Optional[int]
            Amount to refund in smallest currency unit.
            If omitted, a full refund is issued.

        reason : typing.Optional[CreateRefundRequestReason]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Refund]
            Refund created
        """
        _response = self._client_wrapper.httpx_client.request(
            "refunds",
            method="POST",
            json={
                "charge_id": charge_id,
                "amount": amount,
                "reason": reason,
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Refund,
                    parse_obj_as(
                        type_=Refund,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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


class AsyncRawRefundsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create_refund(
        self,
        *,
        charge_id: str,
        idempotency_key: typing.Optional[str] = None,
        amount: typing.Optional[int] = OMIT,
        reason: typing.Optional[CreateRefundRequestReason] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Refund]:
        """
        Creates a full or partial refund for a previously succeeded charge.

        - **Card refunds**: Processed within 5-10 business days
        - **ACH refunds**: Processed within 3-5 business days
        - **RTP refunds**: Not supported (use a new outbound payment instead)
        - **Wire refunds**: Manual process, contact support

        Parameters
        ----------
        charge_id : str
            ID of the charge to refund

        idempotency_key : typing.Optional[str]
            Unique key to ensure idempotent requests. Use a UUID v4.
            Requests with the same key within 24 hours return the cached response.

        amount : typing.Optional[int]
            Amount to refund in smallest currency unit.
            If omitted, a full refund is issued.

        reason : typing.Optional[CreateRefundRequestReason]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Refund]
            Refund created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "refunds",
            method="POST",
            json={
                "charge_id": charge_id,
                "amount": amount,
                "reason": reason,
                "metadata": metadata,
            },
            headers={
                "content-type": "application/json",
                "Idempotency-Key": str(idempotency_key) if idempotency_key is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Refund,
                    parse_obj_as(
                        type_=Refund,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error,
                        parse_obj_as(
                            type_=Error,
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
