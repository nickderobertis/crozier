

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
from ..errors.internal_server_error import InternalServerError
from ..errors.unauthorized_error import UnauthorizedError
from ..errors.unprocessable_entity_error import UnprocessableEntityError
from ..types.bad_request_error_body import BadRequestErrorBody
from ..types.business_entity import BusinessEntity
from ..types.capabilities_list import CapabilitiesList
from ..types.country_code import CountryCode
from ..types.create_referral_data_response import CreateReferralDataResponse
from ..types.dependent_process_list import DependentProcessList
from ..types.email_address import EmailAddress
from ..types.error500 import Error500
from ..types.financial_instruments import FinancialInstruments
from ..types.forbidden_error_body import ForbiddenErrorBody
from ..types.individual_owner_list import IndividualOwnerList
from ..types.language import Language
from ..types.legal_consent_list import LegalConsentList
from ..types.operation_list import OperationList
from ..types.partner_config_override import PartnerConfigOverride
from ..types.payout_attributes import PayoutAttributes
from ..types.product_list import ProductList
from ..types.referral_data_response import ReferralDataResponse
from ..types.unauthorized_error_body import UnauthorizedErrorBody
from ..types.unprocessable_entity_error_body import UnprocessableEntityErrorBody
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPartnerReferralsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def create(
        self,
        *,
        operations: OperationList,
        legal_consents: LegalConsentList,
        email: typing.Optional[EmailAddress] = OMIT,
        preferred_language_code: typing.Optional[Language] = OMIT,
        tracking_id: typing.Optional[str] = OMIT,
        partner_config_override: typing.Optional[PartnerConfigOverride] = OMIT,
        financial_instruments: typing.Optional[FinancialInstruments] = OMIT,
        products: typing.Optional[ProductList] = OMIT,
        capabilities: typing.Optional[CapabilitiesList] = OMIT,
        outside_process_dependencies: typing.Optional[DependentProcessList] = OMIT,
        payout_attributes: typing.Optional[PayoutAttributes] = OMIT,
        legal_country_code: typing.Optional[CountryCode] = OMIT,
        individual_owners: typing.Optional[IndividualOwnerList] = OMIT,
        business_entity: typing.Optional[BusinessEntity] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateReferralDataResponse]:
        """
        Creates a partner referral that is shared by the partner or API caller. The partner referral is used to onboard the seller, and contains the seller's personal, business, financial and operations.

        Parameters
        ----------
        operations : OperationList

        legal_consents : LegalConsentList

        email : typing.Optional[EmailAddress]
            Email address of the customer used to create the account.

        preferred_language_code : typing.Optional[Language]
            The preferred [locale code](/docs/api/reference/locale-codes/) to use in the onboarding flow for the customer.

        tracking_id : typing.Optional[str]
            The partner's unique identifier for this customer in their system which can be used to track user in PayPal.

        partner_config_override : typing.Optional[PartnerConfigOverride]
            The configuration property that the partner intends to override for this onboarding request.

        financial_instruments : typing.Optional[FinancialInstruments]
            Array of financial instruments attached to the customer's account.

        products : typing.Optional[ProductList]

        capabilities : typing.Optional[CapabilitiesList]

        outside_process_dependencies : typing.Optional[DependentProcessList]

        payout_attributes : typing.Optional[PayoutAttributes]
            Payout specific attributes.

        legal_country_code : typing.Optional[CountryCode]
            Legal Country Code.

        individual_owners : typing.Optional[IndividualOwnerList]

        business_entity : typing.Optional[BusinessEntity]
            Business entity of the account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateReferralDataResponse]
            A successful request returns the HTTP `201 Created` status code and a JSON response body that contains a [HATEOAS link](/docs/api/overview/#hateoas-links) to show the referral data and an `action_url` to which you redirect the customer in a browser to complete the signup process. The `partner_referral_id` token is appended to the URL.
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/customer/partner-referrals",
            method="POST",
            json={
                "email": email,
                "preferred_language_code": preferred_language_code,
                "tracking_id": tracking_id,
                "partner_config_override": convert_and_respect_annotation_metadata(
                    object_=partner_config_override, annotation=PartnerConfigOverride, direction="write"
                ),
                "financial_instruments": convert_and_respect_annotation_metadata(
                    object_=financial_instruments, annotation=FinancialInstruments, direction="write"
                ),
                "operations": convert_and_respect_annotation_metadata(
                    object_=operations, annotation=OperationList, direction="write"
                ),
                "products": products,
                "capabilities": capabilities,
                "outside_process_dependencies": outside_process_dependencies,
                "legal_consents": convert_and_respect_annotation_metadata(
                    object_=legal_consents, annotation=LegalConsentList, direction="write"
                ),
                "payout_attributes": convert_and_respect_annotation_metadata(
                    object_=payout_attributes, annotation=PayoutAttributes, direction="write"
                ),
                "legal_country_code": legal_country_code,
                "individual_owners": convert_and_respect_annotation_metadata(
                    object_=individual_owners, annotation=IndividualOwnerList, direction="write"
                ),
                "business_entity": convert_and_respect_annotation_metadata(
                    object_=business_entity, annotation=BusinessEntity, direction="write"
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
                    CreateReferralDataResponse,
                    parse_obj_as(
                        type_=CreateReferralDataResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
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

    def read(
        self, partner_referral_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ReferralDataResponse]:
        """
        Shows details by ID for referral data that was shared by the partner or API caller.

        Parameters
        ----------
        partner_referral_id : str
            The ID of the partner-referrals data for which to show details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ReferralDataResponse]
            A successful request returns the HTTP `200 OK` status code and a JSON response body that shows referral data.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/customer/partner-referrals/{encode_path_param(partner_referral_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReferralDataResponse,
                    parse_obj_as(
                        type_=ReferralDataResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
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


class AsyncRawPartnerReferralsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def create(
        self,
        *,
        operations: OperationList,
        legal_consents: LegalConsentList,
        email: typing.Optional[EmailAddress] = OMIT,
        preferred_language_code: typing.Optional[Language] = OMIT,
        tracking_id: typing.Optional[str] = OMIT,
        partner_config_override: typing.Optional[PartnerConfigOverride] = OMIT,
        financial_instruments: typing.Optional[FinancialInstruments] = OMIT,
        products: typing.Optional[ProductList] = OMIT,
        capabilities: typing.Optional[CapabilitiesList] = OMIT,
        outside_process_dependencies: typing.Optional[DependentProcessList] = OMIT,
        payout_attributes: typing.Optional[PayoutAttributes] = OMIT,
        legal_country_code: typing.Optional[CountryCode] = OMIT,
        individual_owners: typing.Optional[IndividualOwnerList] = OMIT,
        business_entity: typing.Optional[BusinessEntity] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateReferralDataResponse]:
        """
        Creates a partner referral that is shared by the partner or API caller. The partner referral is used to onboard the seller, and contains the seller's personal, business, financial and operations.

        Parameters
        ----------
        operations : OperationList

        legal_consents : LegalConsentList

        email : typing.Optional[EmailAddress]
            Email address of the customer used to create the account.

        preferred_language_code : typing.Optional[Language]
            The preferred [locale code](/docs/api/reference/locale-codes/) to use in the onboarding flow for the customer.

        tracking_id : typing.Optional[str]
            The partner's unique identifier for this customer in their system which can be used to track user in PayPal.

        partner_config_override : typing.Optional[PartnerConfigOverride]
            The configuration property that the partner intends to override for this onboarding request.

        financial_instruments : typing.Optional[FinancialInstruments]
            Array of financial instruments attached to the customer's account.

        products : typing.Optional[ProductList]

        capabilities : typing.Optional[CapabilitiesList]

        outside_process_dependencies : typing.Optional[DependentProcessList]

        payout_attributes : typing.Optional[PayoutAttributes]
            Payout specific attributes.

        legal_country_code : typing.Optional[CountryCode]
            Legal Country Code.

        individual_owners : typing.Optional[IndividualOwnerList]

        business_entity : typing.Optional[BusinessEntity]
            Business entity of the account.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateReferralDataResponse]
            A successful request returns the HTTP `201 Created` status code and a JSON response body that contains a [HATEOAS link](/docs/api/overview/#hateoas-links) to show the referral data and an `action_url` to which you redirect the customer in a browser to complete the signup process. The `partner_referral_id` token is appended to the URL.
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/customer/partner-referrals",
            method="POST",
            json={
                "email": email,
                "preferred_language_code": preferred_language_code,
                "tracking_id": tracking_id,
                "partner_config_override": convert_and_respect_annotation_metadata(
                    object_=partner_config_override, annotation=PartnerConfigOverride, direction="write"
                ),
                "financial_instruments": convert_and_respect_annotation_metadata(
                    object_=financial_instruments, annotation=FinancialInstruments, direction="write"
                ),
                "operations": convert_and_respect_annotation_metadata(
                    object_=operations, annotation=OperationList, direction="write"
                ),
                "products": products,
                "capabilities": capabilities,
                "outside_process_dependencies": outside_process_dependencies,
                "legal_consents": convert_and_respect_annotation_metadata(
                    object_=legal_consents, annotation=LegalConsentList, direction="write"
                ),
                "payout_attributes": convert_and_respect_annotation_metadata(
                    object_=payout_attributes, annotation=PayoutAttributes, direction="write"
                ),
                "legal_country_code": legal_country_code,
                "individual_owners": convert_and_respect_annotation_metadata(
                    object_=individual_owners, annotation=IndividualOwnerList, direction="write"
                ),
                "business_entity": convert_and_respect_annotation_metadata(
                    object_=business_entity, annotation=BusinessEntity, direction="write"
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
                    CreateReferralDataResponse,
                    parse_obj_as(
                        type_=CreateReferralDataResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        BadRequestErrorBody,
                        parse_obj_as(
                            type_=BadRequestErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 422:
                raise UnprocessableEntityError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnprocessableEntityErrorBody,
                        parse_obj_as(
                            type_=UnprocessableEntityErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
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

    async def read(
        self, partner_referral_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ReferralDataResponse]:
        """
        Shows details by ID for referral data that was shared by the partner or API caller.

        Parameters
        ----------
        partner_referral_id : str
            The ID of the partner-referrals data for which to show details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ReferralDataResponse]
            A successful request returns the HTTP `200 OK` status code and a JSON response body that shows referral data.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/customer/partner-referrals/{encode_path_param(partner_referral_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ReferralDataResponse,
                    parse_obj_as(
                        type_=ReferralDataResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        UnauthorizedErrorBody,
                        parse_obj_as(
                            type_=UnauthorizedErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ForbiddenErrorBody,
                        parse_obj_as(
                            type_=ForbiddenErrorBody,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Error500,
                        parse_obj_as(
                            type_=Error500,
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
