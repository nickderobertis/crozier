

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.dispute import Dispute
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawDisputesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_dispute(
        self, dispute_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Dispute]:
        """
        Retrieves details of a chargeback or inquiry dispute.

        Parameters
        ----------
        dispute_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dispute]
            Dispute details
        """
        _response = self._client_wrapper.httpx_client.request(
            f"disputes/{encode_path_param(dispute_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dispute,
                    parse_obj_as(
                        type_=Dispute,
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

    def submit_dispute_evidence(
        self,
        dispute_id: str,
        *,
        customer_communication: typing.Optional[str] = OMIT,
        receipt: typing.Optional[str] = OMIT,
        service_documentation: typing.Optional[str] = OMIT,
        shipping_tracking: typing.Optional[str] = OMIT,
        uncategorized_text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Dispute]:
        """
        Submit evidence to contest a dispute. Evidence must be submitted before
        the `evidence_due_by` deadline. Once submitted, evidence cannot be modified.

        Parameters
        ----------
        dispute_id : str

        customer_communication : typing.Optional[str]
            Relevant emails or chat logs with the customer

        receipt : typing.Optional[str]
            URL to the receipt or proof of delivery

        service_documentation : typing.Optional[str]
            Documentation proving the service was provided

        shipping_tracking : typing.Optional[str]
            Shipping carrier and tracking number

        uncategorized_text : typing.Optional[str]
            Any additional context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Dispute]
            Evidence submitted
        """
        _response = self._client_wrapper.httpx_client.request(
            f"disputes/{encode_path_param(dispute_id)}/evidence",
            method="POST",
            json={
                "customer_communication": customer_communication,
                "receipt": receipt,
                "service_documentation": service_documentation,
                "shipping_tracking": shipping_tracking,
                "uncategorized_text": uncategorized_text,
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
                    Dispute,
                    parse_obj_as(
                        type_=Dispute,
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


class AsyncRawDisputesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_dispute(
        self, dispute_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Dispute]:
        """
        Retrieves details of a chargeback or inquiry dispute.

        Parameters
        ----------
        dispute_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dispute]
            Dispute details
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"disputes/{encode_path_param(dispute_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Dispute,
                    parse_obj_as(
                        type_=Dispute,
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

    async def submit_dispute_evidence(
        self,
        dispute_id: str,
        *,
        customer_communication: typing.Optional[str] = OMIT,
        receipt: typing.Optional[str] = OMIT,
        service_documentation: typing.Optional[str] = OMIT,
        shipping_tracking: typing.Optional[str] = OMIT,
        uncategorized_text: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Dispute]:
        """
        Submit evidence to contest a dispute. Evidence must be submitted before
        the `evidence_due_by` deadline. Once submitted, evidence cannot be modified.

        Parameters
        ----------
        dispute_id : str

        customer_communication : typing.Optional[str]
            Relevant emails or chat logs with the customer

        receipt : typing.Optional[str]
            URL to the receipt or proof of delivery

        service_documentation : typing.Optional[str]
            Documentation proving the service was provided

        shipping_tracking : typing.Optional[str]
            Shipping carrier and tracking number

        uncategorized_text : typing.Optional[str]
            Any additional context

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Dispute]
            Evidence submitted
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"disputes/{encode_path_param(dispute_id)}/evidence",
            method="POST",
            json={
                "customer_communication": customer_communication,
                "receipt": receipt,
                "service_documentation": service_documentation,
                "shipping_tracking": shipping_tracking,
                "uncategorized_text": uncategorized_text,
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
                    Dispute,
                    parse_obj_as(
                        type_=Dispute,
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
