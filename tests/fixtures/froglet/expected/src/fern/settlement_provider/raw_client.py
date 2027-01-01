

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
from ..errors.internal_server_error import InternalServerError
from ..errors.not_found_error import NotFoundError
from ..types.deal_record import DealRecord
from ..types.signed_artifact import SignedArtifact
from .types.get_deal_invoice_bundle_response import GetDealInvoiceBundleResponse
from .types.verify_invoice_bundle_response import VerifyInvoiceBundleResponse
from .types.verify_receipt_response import VerifyReceiptResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSettlementProviderClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def release_deal_preimage(
        self,
        deal_id: str,
        *,
        success_preimage: str,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[DealRecord]:
        """
        The requester calls this after confirming the result. Supplying the `success_preimage` allows the provider to settle the success-fee invoice. Optionally the requester can supply `expected_result_hash` for the provider to verify before releasing.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage whose SHA-256 matches the `success_payment_hash` in the deal.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 of the expected result. If supplied, the provider will verify the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DealRecord]
            Deal updated; preimage released.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}/accept",
            method="POST",
            json={
                "success_preimage": success_preimage,
                "expected_result_hash": expected_result_hash,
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
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def mock_pay_deal(
        self, deal_id: str, *, success_preimage: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DealRecord]:
        """
        Simulates Lightning payment on both invoice bundle legs. Only available when the node is running in `mock_hold_invoice` payment mode. Used in integration tests and local development to advance deals without a real Lightning node.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage to settle the success-fee invoice.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[DealRecord]
            Deal record after mock payment.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}/mock-pay",
            method="POST",
            json={
                "success_preimage": success_preimage,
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
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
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

    def get_deal_invoice_bundle(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDealInvoiceBundleResponse]:
        """
        Returns the signed `invoice_bundle` artifact for a deal that uses Lightning settlement. Contains two BOLT-11 hold invoices: `base_fee` (must be paid before execution) and `success_fee` (settled on success by the requester releasing the preimage).

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDealInvoiceBundleResponse]
            Signed invoice bundle artifact.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}/invoice-bundle",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDealInvoiceBundleResponse,
                    parse_obj_as(
                        type_=GetDealInvoiceBundleResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    def verify_invoice_bundle(
        self,
        *,
        bundle: SignedArtifact,
        quote: SignedArtifact,
        deal: SignedArtifact,
        requester_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[VerifyInvoiceBundleResponse]:
        """
        Verifies the signature on an invoice bundle artifact and validates that it is correctly bound to the provided quote and deal artifacts. Returns a report listing any validation issues found.

        Parameters
        ----------
        bundle : SignedArtifact
            The signed invoice bundle artifact to verify.

        quote : SignedArtifact
            The signed quote artifact the bundle is bound to.

        deal : SignedArtifact
            The signed deal artifact the bundle is bound to.

        requester_id : typing.Optional[str]
            Optional requester ID to verify. If omitted, the check is skipped.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerifyInvoiceBundleResponse]
            Verification report.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/invoice-bundles/verify",
            method="POST",
            json={
                "bundle": convert_and_respect_annotation_metadata(
                    object_=bundle, annotation=SignedArtifact, direction="write"
                ),
                "quote": convert_and_respect_annotation_metadata(
                    object_=quote, annotation=SignedArtifact, direction="write"
                ),
                "deal": convert_and_respect_annotation_metadata(
                    object_=deal, annotation=SignedArtifact, direction="write"
                ),
                "requester_id": requester_id,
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
                    VerifyInvoiceBundleResponse,
                    parse_obj_as(
                        type_=VerifyInvoiceBundleResponse,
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

    def verify_receipt(
        self, *, receipt: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[VerifyReceiptResponse]:
        """
        Verifies the BIP340 Schnorr signature and semantic integrity of a `receipt` SignedArtifact. Returns a simple `{valid: bool}` response plus any validation issues.

        Parameters
        ----------
        receipt : SignedArtifact
            The signed receipt artifact to verify.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[VerifyReceiptResponse]
            Verification result.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/receipts/verify",
            method="POST",
            json={
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=SignedArtifact, direction="write"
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
                    VerifyReceiptResponse,
                    parse_obj_as(
                        type_=VerifyReceiptResponse,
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


class AsyncRawSettlementProviderClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def release_deal_preimage(
        self,
        deal_id: str,
        *,
        success_preimage: str,
        expected_result_hash: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[DealRecord]:
        """
        The requester calls this after confirming the result. Supplying the `success_preimage` allows the provider to settle the success-fee invoice. Optionally the requester can supply `expected_result_hash` for the provider to verify before releasing.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage whose SHA-256 matches the `success_payment_hash` in the deal.

        expected_result_hash : typing.Optional[str]
            Optional SHA-256 of the expected result. If supplied, the provider will verify the actual result hash matches before releasing the preimage.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DealRecord]
            Deal updated; preimage released.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}/accept",
            method="POST",
            json={
                "success_preimage": success_preimage,
                "expected_result_hash": expected_result_hash,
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
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def mock_pay_deal(
        self, deal_id: str, *, success_preimage: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DealRecord]:
        """
        Simulates Lightning payment on both invoice bundle legs. Only available when the node is running in `mock_hold_invoice` payment mode. Used in integration tests and local development to advance deals without a real Lightning node.

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        success_preimage : str
            Hex-encoded 32-byte preimage to settle the success-fee invoice.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[DealRecord]
            Deal record after mock payment.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}/mock-pay",
            method="POST",
            json={
                "success_preimage": success_preimage,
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
                    DealRecord,
                    parse_obj_as(
                        type_=DealRecord,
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

    async def get_deal_invoice_bundle(
        self, deal_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDealInvoiceBundleResponse]:
        """
        Returns the signed `invoice_bundle` artifact for a deal that uses Lightning settlement. Contains two BOLT-11 hold invoices: `base_fee` (must be paid before execution) and `success_fee` (settled on success by the requester releasing the preimage).

        Parameters
        ----------
        deal_id : str
            Deal identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDealInvoiceBundleResponse]
            Signed invoice bundle artifact.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/provider/deals/{encode_path_param(deal_id)}/invoice-bundle",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDealInvoiceBundleResponse,
                    parse_obj_as(
                        type_=GetDealInvoiceBundleResponse,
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
            if _response.status_code == 500:
                raise InternalServerError(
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

    async def verify_invoice_bundle(
        self,
        *,
        bundle: SignedArtifact,
        quote: SignedArtifact,
        deal: SignedArtifact,
        requester_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[VerifyInvoiceBundleResponse]:
        """
        Verifies the signature on an invoice bundle artifact and validates that it is correctly bound to the provided quote and deal artifacts. Returns a report listing any validation issues found.

        Parameters
        ----------
        bundle : SignedArtifact
            The signed invoice bundle artifact to verify.

        quote : SignedArtifact
            The signed quote artifact the bundle is bound to.

        deal : SignedArtifact
            The signed deal artifact the bundle is bound to.

        requester_id : typing.Optional[str]
            Optional requester ID to verify. If omitted, the check is skipped.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerifyInvoiceBundleResponse]
            Verification report.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/invoice-bundles/verify",
            method="POST",
            json={
                "bundle": convert_and_respect_annotation_metadata(
                    object_=bundle, annotation=SignedArtifact, direction="write"
                ),
                "quote": convert_and_respect_annotation_metadata(
                    object_=quote, annotation=SignedArtifact, direction="write"
                ),
                "deal": convert_and_respect_annotation_metadata(
                    object_=deal, annotation=SignedArtifact, direction="write"
                ),
                "requester_id": requester_id,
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
                    VerifyInvoiceBundleResponse,
                    parse_obj_as(
                        type_=VerifyInvoiceBundleResponse,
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

    async def verify_receipt(
        self, *, receipt: SignedArtifact, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[VerifyReceiptResponse]:
        """
        Verifies the BIP340 Schnorr signature and semantic integrity of a `receipt` SignedArtifact. Returns a simple `{valid: bool}` response plus any validation issues.

        Parameters
        ----------
        receipt : SignedArtifact
            The signed receipt artifact to verify.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[VerifyReceiptResponse]
            Verification result.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/receipts/verify",
            method="POST",
            json={
                "receipt": convert_and_respect_annotation_metadata(
                    object_=receipt, annotation=SignedArtifact, direction="write"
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
                    VerifyReceiptResponse,
                    parse_obj_as(
                        type_=VerifyReceiptResponse,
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
