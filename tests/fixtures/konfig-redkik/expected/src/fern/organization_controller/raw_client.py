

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
from ..errors.forbidden_error import ForbiddenError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.forbidden import Forbidden
from ..types.organization import Organization
from ..types.organization_chart_dto import OrganizationChartDto
from ..types.organization_dto import OrganizationDto
from ..types.organization_dto_system import OrganizationDtoSystem
from ..types.organization_form_dto import OrganizationFormDto
from ..types.organization_insurers_dto import OrganizationInsurersDto
from ..types.organization_name_dto import OrganizationNameDto
from ..types.organization_policy_dto import OrganizationPolicyDto
from ..types.organization_policy_form_dto import OrganizationPolicyFormDto
from ..types.public_setup_response import PublicSetupResponse
from ..types.unauthorized import Unauthorized
from ..types.user import User
from ..types.where_filter import WhereFilter
from .types.organization_form_dto_creation_additional_fields_item import OrganizationFormDtoCreationAdditionalFieldsItem
from .types.organization_form_dto_creation_allowed_address_types_item import (
    OrganizationFormDtoCreationAllowedAddressTypesItem,
)
from .types.organization_form_dto_creation_cost_breakdown import OrganizationFormDtoCreationCostBreakdown
from .types.organization_form_dto_update_additional_fields_item import OrganizationFormDtoUpdateAdditionalFieldsItem
from .types.organization_form_dto_update_allowed_address_types_item import (
    OrganizationFormDtoUpdateAllowedAddressTypesItem,
)
from .types.organization_form_dto_update_cost_breakdown import OrganizationFormDtoUpdateCostBreakdown
from .types.organizations_fetch_api_tokens_response import OrganizationsFetchApiTokensResponse
from .types.organizations_fetch_endorsements_response import OrganizationsFetchEndorsementsResponse
from .types.organizations_fetch_response import OrganizationsFetchResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawOrganizationControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def organizations_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationsFetchResponse]:
        """
        Fetches organizations in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationsFetchResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "globalFilter": global_filter,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationsFetchResponse,
                    parse_obj_as(
                        type_=OrganizationsFetchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_create(
        self,
        *,
        name: str,
        allow_quotation: bool,
        type: float,
        allow_referrals: bool,
        allow_confirm: bool,
        allow_modify_booking_fee: bool,
        allow_beneficiary: bool,
        allow_multi_commodity: bool,
        allow_claims: bool,
        require_notification: bool,
        notification_method: float,
        hide_costs: bool,
        cost_breakdown: OrganizationFormDtoCreationCostBreakdown,
        require_confirmation: bool,
        id: typing.Optional[str] = OMIT,
        allow_pay_card: typing.Optional[bool] = OMIT,
        allow_pay_invoice: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_card: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_invoice: typing.Optional[bool] = OMIT,
        allowed_immediate_payment_types: typing.Optional[typing.Sequence[str]] = OMIT,
        allow_consignee: typing.Optional[bool] = OMIT,
        allow_letter_of_credit: typing.Optional[bool] = OMIT,
        allow_user_claim: typing.Optional[bool] = OMIT,
        allow_policy_modify_tech_fee: typing.Optional[bool] = OMIT,
        users: typing.Optional[typing.Sequence[User]] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        stripe_account_id: typing.Optional[str] = OMIT,
        external_reference: typing.Optional[str] = OMIT,
        reference_prefix: typing.Optional[str] = OMIT,
        public_url: typing.Optional[str] = OMIT,
        public_date_format: typing.Optional[str] = OMIT,
        public_locale: typing.Optional[str] = OMIT,
        allow_refer_accepted: typing.Optional[bool] = OMIT,
        claim_template_id: typing.Optional[str] = OMIT,
        last_invoiced_at: typing.Optional[str] = OMIT,
        invoice_customer_id: typing.Optional[str] = OMIT,
        billing_address: typing.Optional[str] = OMIT,
        billing_email: typing.Optional[str] = OMIT,
        contact_email: typing.Optional[str] = OMIT,
        hide_zero_values: typing.Optional[bool] = OMIT,
        street: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postcode: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        formatted: typing.Optional[str] = OMIT,
        tax_ruleset_id: typing.Optional[str] = OMIT,
        descendants: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_address_types: typing.Optional[
            typing.Sequence[OrganizationFormDtoCreationAllowedAddressTypesItem]
        ] = OMIT,
        additional_fields: typing.Optional[typing.Sequence[OrganizationFormDtoCreationAdditionalFieldsItem]] = OMIT,
        enforce_tracking_code: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationFormDto]:
        """
        Parameters
        ----------
        name : str

        allow_quotation : bool

        type : float

        allow_referrals : bool

        allow_confirm : bool

        allow_modify_booking_fee : bool

        allow_beneficiary : bool

        allow_multi_commodity : bool

        allow_claims : bool

        require_notification : bool

        notification_method : float

        hide_costs : bool

        cost_breakdown : OrganizationFormDtoCreationCostBreakdown

        require_confirmation : bool

        id : typing.Optional[str]

        allow_pay_card : typing.Optional[bool]

        allow_pay_invoice : typing.Optional[bool]

        allow_confirmation_pay_card : typing.Optional[bool]

        allow_confirmation_pay_invoice : typing.Optional[bool]

        allowed_immediate_payment_types : typing.Optional[typing.Sequence[str]]

        allow_consignee : typing.Optional[bool]

        allow_letter_of_credit : typing.Optional[bool]

        allow_user_claim : typing.Optional[bool]

        allow_policy_modify_tech_fee : typing.Optional[bool]

        users : typing.Optional[typing.Sequence[User]]

        parent_id : typing.Optional[str]

        stripe_account_id : typing.Optional[str]

        external_reference : typing.Optional[str]

        reference_prefix : typing.Optional[str]

        public_url : typing.Optional[str]

        public_date_format : typing.Optional[str]

        public_locale : typing.Optional[str]

        allow_refer_accepted : typing.Optional[bool]

        claim_template_id : typing.Optional[str]

        last_invoiced_at : typing.Optional[str]

        invoice_customer_id : typing.Optional[str]

        billing_address : typing.Optional[str]

        billing_email : typing.Optional[str]

        contact_email : typing.Optional[str]

        hide_zero_values : typing.Optional[bool]

        street : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postcode : typing.Optional[str]

        country : typing.Optional[str]

        formatted : typing.Optional[str]

        tax_ruleset_id : typing.Optional[str]

        descendants : typing.Optional[typing.Sequence[str]]

        allowed_address_types : typing.Optional[typing.Sequence[OrganizationFormDtoCreationAllowedAddressTypesItem]]

        additional_fields : typing.Optional[typing.Sequence[OrganizationFormDtoCreationAdditionalFieldsItem]]

        enforce_tracking_code : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationFormDto]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations",
            method="POST",
            json={
                "id": id,
                "name": name,
                "allowQuotation": allow_quotation,
                "allowPayCard": allow_pay_card,
                "allowPayInvoice": allow_pay_invoice,
                "allowConfirmationPayCard": allow_confirmation_pay_card,
                "allowConfirmationPayInvoice": allow_confirmation_pay_invoice,
                "allowedImmediatePaymentTypes": allowed_immediate_payment_types,
                "allowConsignee": allow_consignee,
                "allowLetterOfCredit": allow_letter_of_credit,
                "allowUserClaim": allow_user_claim,
                "allowPolicyModifyTechFee": allow_policy_modify_tech_fee,
                "type": type,
                "users": convert_and_respect_annotation_metadata(
                    object_=users, annotation=typing.Sequence[User], direction="write"
                ),
                "parentId": parent_id,
                "stripeAccountId": stripe_account_id,
                "externalReference": external_reference,
                "referencePrefix": reference_prefix,
                "publicUrl": public_url,
                "publicDateFormat": public_date_format,
                "publicLocale": public_locale,
                "allowReferrals": allow_referrals,
                "allowReferAccepted": allow_refer_accepted,
                "allowConfirm": allow_confirm,
                "allowModifyBookingFee": allow_modify_booking_fee,
                "allowBeneficiary": allow_beneficiary,
                "allowMultiCommodity": allow_multi_commodity,
                "allowClaims": allow_claims,
                "claimTemplateId": claim_template_id,
                "lastInvoicedAt": last_invoiced_at,
                "invoiceCustomerId": invoice_customer_id,
                "billingAddress": billing_address,
                "billingEmail": billing_email,
                "requireNotification": require_notification,
                "notificationMethod": notification_method,
                "contactEmail": contact_email,
                "hideCosts": hide_costs,
                "costBreakdown": cost_breakdown,
                "hideZeroValues": hide_zero_values,
                "requireConfirmation": require_confirmation,
                "street": street,
                "city": city,
                "state": state,
                "postcode": postcode,
                "country": country,
                "formatted": formatted,
                "taxRulesetId": tax_ruleset_id,
                "descendants": descendants,
                "allowedAddressTypes": allowed_address_types,
                "additionalFields": convert_and_respect_annotation_metadata(
                    object_=additional_fields,
                    annotation=typing.Sequence[OrganizationFormDtoCreationAdditionalFieldsItem],
                    direction="write",
                ),
                "enforceTrackingCode": enforce_tracking_code,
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
                    OrganizationFormDto,
                    parse_obj_as(
                        type_=OrganizationFormDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_fetch_chart(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrganizationChartDto]:
        """
        Fetches organization hierarchy chart

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationChartDto]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/chart",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationChartDto,
                    parse_obj_as(
                        type_=OrganizationChartDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_fetch_all(
        self,
        *,
        skip: typing.Optional[float] = None,
        take: typing.Optional[float] = None,
        relations: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[OrganizationDto]]:
        """
        Parameters
        ----------
        skip : typing.Optional[float]

        take : typing.Optional[float]

        relations : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        order : typing.Optional[typing.Dict[str, typing.Any]]

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OrganizationDto]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/find",
            method="GET",
            params={
                "skip": skip,
                "take": take,
                "relations": relations,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_find_by_ids(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[OrganizationDtoSystem]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OrganizationDtoSystem]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/find/ids",
            method="GET",
            params={
                "ids": ids,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationDtoSystem],
                    parse_obj_as(
                        type_=typing.List[OrganizationDtoSystem],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_list_all(
        self,
        *,
        skip: typing.Optional[float] = None,
        take: typing.Optional[float] = None,
        relations: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[OrganizationNameDto]]:
        """
        Parameters
        ----------
        skip : typing.Optional[float]

        take : typing.Optional[float]

        relations : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        order : typing.Optional[typing.Dict[str, typing.Any]]

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OrganizationNameDto]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/list",
            method="GET",
            params={
                "skip": skip,
                "take": take,
                "relations": relations,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationNameDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationNameDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_fetch_endorsements(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationsFetchEndorsementsResponse]:
        """
        Parameters
        ----------
        id : str

        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationsFetchEndorsementsResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/endorsements",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "globalFilter": global_filter,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationsFetchEndorsementsResponse,
                    parse_obj_as(
                        type_=OrganizationsFetchEndorsementsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Organization]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Organization]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Organization,
                    parse_obj_as(
                        type_=Organization,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_soft_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[bool]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[bool]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_update(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        allow_quotation: typing.Optional[bool] = OMIT,
        allow_pay_card: typing.Optional[bool] = OMIT,
        allow_pay_invoice: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_card: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_invoice: typing.Optional[bool] = OMIT,
        allowed_immediate_payment_types: typing.Optional[typing.Sequence[str]] = OMIT,
        allow_consignee: typing.Optional[bool] = OMIT,
        allow_letter_of_credit: typing.Optional[bool] = OMIT,
        allow_user_claim: typing.Optional[bool] = OMIT,
        allow_policy_modify_tech_fee: typing.Optional[bool] = OMIT,
        type: typing.Optional[float] = OMIT,
        users: typing.Optional[typing.Sequence[User]] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        stripe_account_id: typing.Optional[str] = OMIT,
        external_reference: typing.Optional[str] = OMIT,
        reference_prefix: typing.Optional[str] = OMIT,
        public_url: typing.Optional[str] = OMIT,
        public_date_format: typing.Optional[str] = OMIT,
        public_locale: typing.Optional[str] = OMIT,
        allow_referrals: typing.Optional[bool] = OMIT,
        allow_refer_accepted: typing.Optional[bool] = OMIT,
        allow_confirm: typing.Optional[bool] = OMIT,
        allow_modify_booking_fee: typing.Optional[bool] = OMIT,
        allow_beneficiary: typing.Optional[bool] = OMIT,
        allow_multi_commodity: typing.Optional[bool] = OMIT,
        allow_claims: typing.Optional[bool] = OMIT,
        claim_template_id: typing.Optional[str] = OMIT,
        last_invoiced_at: typing.Optional[str] = OMIT,
        invoice_customer_id: typing.Optional[str] = OMIT,
        billing_address: typing.Optional[str] = OMIT,
        billing_email: typing.Optional[str] = OMIT,
        require_notification: typing.Optional[bool] = OMIT,
        notification_method: typing.Optional[float] = OMIT,
        contact_email: typing.Optional[str] = OMIT,
        hide_costs: typing.Optional[bool] = OMIT,
        cost_breakdown: typing.Optional[OrganizationFormDtoUpdateCostBreakdown] = OMIT,
        hide_zero_values: typing.Optional[bool] = OMIT,
        require_confirmation: typing.Optional[bool] = OMIT,
        street: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postcode: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        formatted: typing.Optional[str] = OMIT,
        tax_ruleset_id: typing.Optional[str] = OMIT,
        descendants: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_address_types: typing.Optional[
            typing.Sequence[OrganizationFormDtoUpdateAllowedAddressTypesItem]
        ] = OMIT,
        additional_fields: typing.Optional[typing.Sequence[OrganizationFormDtoUpdateAdditionalFieldsItem]] = OMIT,
        enforce_tracking_code: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationFormDto]:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        allow_quotation : typing.Optional[bool]

        allow_pay_card : typing.Optional[bool]

        allow_pay_invoice : typing.Optional[bool]

        allow_confirmation_pay_card : typing.Optional[bool]

        allow_confirmation_pay_invoice : typing.Optional[bool]

        allowed_immediate_payment_types : typing.Optional[typing.Sequence[str]]

        allow_consignee : typing.Optional[bool]

        allow_letter_of_credit : typing.Optional[bool]

        allow_user_claim : typing.Optional[bool]

        allow_policy_modify_tech_fee : typing.Optional[bool]

        type : typing.Optional[float]

        users : typing.Optional[typing.Sequence[User]]

        parent_id : typing.Optional[str]

        stripe_account_id : typing.Optional[str]

        external_reference : typing.Optional[str]

        reference_prefix : typing.Optional[str]

        public_url : typing.Optional[str]

        public_date_format : typing.Optional[str]

        public_locale : typing.Optional[str]

        allow_referrals : typing.Optional[bool]

        allow_refer_accepted : typing.Optional[bool]

        allow_confirm : typing.Optional[bool]

        allow_modify_booking_fee : typing.Optional[bool]

        allow_beneficiary : typing.Optional[bool]

        allow_multi_commodity : typing.Optional[bool]

        allow_claims : typing.Optional[bool]

        claim_template_id : typing.Optional[str]

        last_invoiced_at : typing.Optional[str]

        invoice_customer_id : typing.Optional[str]

        billing_address : typing.Optional[str]

        billing_email : typing.Optional[str]

        require_notification : typing.Optional[bool]

        notification_method : typing.Optional[float]

        contact_email : typing.Optional[str]

        hide_costs : typing.Optional[bool]

        cost_breakdown : typing.Optional[OrganizationFormDtoUpdateCostBreakdown]

        hide_zero_values : typing.Optional[bool]

        require_confirmation : typing.Optional[bool]

        street : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postcode : typing.Optional[str]

        country : typing.Optional[str]

        formatted : typing.Optional[str]

        tax_ruleset_id : typing.Optional[str]

        descendants : typing.Optional[typing.Sequence[str]]

        allowed_address_types : typing.Optional[typing.Sequence[OrganizationFormDtoUpdateAllowedAddressTypesItem]]

        additional_fields : typing.Optional[typing.Sequence[OrganizationFormDtoUpdateAdditionalFieldsItem]]

        enforce_tracking_code : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationFormDto]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "name": name,
                "allowQuotation": allow_quotation,
                "allowPayCard": allow_pay_card,
                "allowPayInvoice": allow_pay_invoice,
                "allowConfirmationPayCard": allow_confirmation_pay_card,
                "allowConfirmationPayInvoice": allow_confirmation_pay_invoice,
                "allowedImmediatePaymentTypes": allowed_immediate_payment_types,
                "allowConsignee": allow_consignee,
                "allowLetterOfCredit": allow_letter_of_credit,
                "allowUserClaim": allow_user_claim,
                "allowPolicyModifyTechFee": allow_policy_modify_tech_fee,
                "type": type,
                "users": convert_and_respect_annotation_metadata(
                    object_=users, annotation=typing.Sequence[User], direction="write"
                ),
                "parentId": parent_id,
                "stripeAccountId": stripe_account_id,
                "externalReference": external_reference,
                "referencePrefix": reference_prefix,
                "publicUrl": public_url,
                "publicDateFormat": public_date_format,
                "publicLocale": public_locale,
                "allowReferrals": allow_referrals,
                "allowReferAccepted": allow_refer_accepted,
                "allowConfirm": allow_confirm,
                "allowModifyBookingFee": allow_modify_booking_fee,
                "allowBeneficiary": allow_beneficiary,
                "allowMultiCommodity": allow_multi_commodity,
                "allowClaims": allow_claims,
                "claimTemplateId": claim_template_id,
                "lastInvoicedAt": last_invoiced_at,
                "invoiceCustomerId": invoice_customer_id,
                "billingAddress": billing_address,
                "billingEmail": billing_email,
                "requireNotification": require_notification,
                "notificationMethod": notification_method,
                "contactEmail": contact_email,
                "hideCosts": hide_costs,
                "costBreakdown": cost_breakdown,
                "hideZeroValues": hide_zero_values,
                "requireConfirmation": require_confirmation,
                "street": street,
                "city": city,
                "state": state,
                "postcode": postcode,
                "country": country,
                "formatted": formatted,
                "taxRulesetId": tax_ruleset_id,
                "descendants": descendants,
                "allowedAddressTypes": allowed_address_types,
                "additionalFields": convert_and_respect_annotation_metadata(
                    object_=additional_fields,
                    annotation=typing.Sequence[OrganizationFormDtoUpdateAdditionalFieldsItem],
                    direction="write",
                ),
                "enforceTrackingCode": enforce_tracking_code,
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
                    OrganizationFormDto,
                    parse_obj_as(
                        type_=OrganizationFormDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get_stripe_account(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/stripe-account",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get_values_from_tree(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/closure-values",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_fetch_organization_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[OrganizationPolicyDto]]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OrganizationPolicyDto]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/policies",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationPolicyDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationPolicyDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get_with_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrganizationFormDto]:
        """
        Returns detailed information for an organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationFormDto]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/details",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationFormDto,
                    parse_obj_as(
                        type_=OrganizationFormDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_fetch_api_tokens(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrganizationsFetchApiTokensResponse]:
        """
        Parameters
        ----------
        id : str

        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationsFetchApiTokensResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/api-tokens",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "globalFilter": global_filter,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationsFetchApiTokensResponse,
                    parse_obj_as(
                        type_=OrganizationsFetchApiTokensResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get_public_setup(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PublicSetupResponse]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PublicSetupResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/setup",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicSetupResponse,
                    parse_obj_as(
                        type_=PublicSetupResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get_descendant_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/descendantIds",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get_name(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrganizationNameDto]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationNameDto]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationNameDto,
                    parse_obj_as(
                        type_=OrganizationNameDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_get_insured_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[str]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/insured-ids",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_fetch_insurers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[OrganizationNameDto]]:
        """
        Returns list of insurers assigned for requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OrganizationNameDto]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/insurers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationNameDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationNameDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_update_insurers(
        self, id: str, *, insurer_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrganizationInsurersDto]:
        """
        Update list of insurers assigned for organization

        Parameters
        ----------
        id : str

        insurer_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrganizationInsurersDto]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/insurers",
            method="POST",
            json={
                "insurerIds": insurer_ids,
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
                    OrganizationInsurersDto,
                    parse_obj_as(
                        type_=OrganizationInsurersDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_fetch_assigned_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[OrganizationPolicyFormDto]]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OrganizationPolicyFormDto]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/assigned-policies",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationPolicyFormDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationPolicyFormDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    def organizations_assign_policies(
        self,
        id: str,
        *,
        policies: typing.Sequence[OrganizationPolicyFormDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[OrganizationPolicyDto]]:
        """
        Assign policies for requested organization

        Parameters
        ----------
        id : str

        policies : typing.Sequence[OrganizationPolicyFormDto]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[OrganizationPolicyDto]]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/assigned-policies",
            method="POST",
            json={
                "policies": convert_and_respect_annotation_metadata(
                    object_=policies, annotation=typing.Sequence[OrganizationPolicyFormDto], direction="write"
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
                    typing.List[OrganizationPolicyDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationPolicyDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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


class AsyncRawOrganizationControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def organizations_fetch(
        self,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationsFetchResponse]:
        """
        Fetches organizations in batches set by perPage (default 20). Should be used mainly from UI.

        Parameters
        ----------
        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationsFetchResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "globalFilter": global_filter,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationsFetchResponse,
                    parse_obj_as(
                        type_=OrganizationsFetchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_create(
        self,
        *,
        name: str,
        allow_quotation: bool,
        type: float,
        allow_referrals: bool,
        allow_confirm: bool,
        allow_modify_booking_fee: bool,
        allow_beneficiary: bool,
        allow_multi_commodity: bool,
        allow_claims: bool,
        require_notification: bool,
        notification_method: float,
        hide_costs: bool,
        cost_breakdown: OrganizationFormDtoCreationCostBreakdown,
        require_confirmation: bool,
        id: typing.Optional[str] = OMIT,
        allow_pay_card: typing.Optional[bool] = OMIT,
        allow_pay_invoice: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_card: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_invoice: typing.Optional[bool] = OMIT,
        allowed_immediate_payment_types: typing.Optional[typing.Sequence[str]] = OMIT,
        allow_consignee: typing.Optional[bool] = OMIT,
        allow_letter_of_credit: typing.Optional[bool] = OMIT,
        allow_user_claim: typing.Optional[bool] = OMIT,
        allow_policy_modify_tech_fee: typing.Optional[bool] = OMIT,
        users: typing.Optional[typing.Sequence[User]] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        stripe_account_id: typing.Optional[str] = OMIT,
        external_reference: typing.Optional[str] = OMIT,
        reference_prefix: typing.Optional[str] = OMIT,
        public_url: typing.Optional[str] = OMIT,
        public_date_format: typing.Optional[str] = OMIT,
        public_locale: typing.Optional[str] = OMIT,
        allow_refer_accepted: typing.Optional[bool] = OMIT,
        claim_template_id: typing.Optional[str] = OMIT,
        last_invoiced_at: typing.Optional[str] = OMIT,
        invoice_customer_id: typing.Optional[str] = OMIT,
        billing_address: typing.Optional[str] = OMIT,
        billing_email: typing.Optional[str] = OMIT,
        contact_email: typing.Optional[str] = OMIT,
        hide_zero_values: typing.Optional[bool] = OMIT,
        street: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postcode: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        formatted: typing.Optional[str] = OMIT,
        tax_ruleset_id: typing.Optional[str] = OMIT,
        descendants: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_address_types: typing.Optional[
            typing.Sequence[OrganizationFormDtoCreationAllowedAddressTypesItem]
        ] = OMIT,
        additional_fields: typing.Optional[typing.Sequence[OrganizationFormDtoCreationAdditionalFieldsItem]] = OMIT,
        enforce_tracking_code: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationFormDto]:
        """
        Parameters
        ----------
        name : str

        allow_quotation : bool

        type : float

        allow_referrals : bool

        allow_confirm : bool

        allow_modify_booking_fee : bool

        allow_beneficiary : bool

        allow_multi_commodity : bool

        allow_claims : bool

        require_notification : bool

        notification_method : float

        hide_costs : bool

        cost_breakdown : OrganizationFormDtoCreationCostBreakdown

        require_confirmation : bool

        id : typing.Optional[str]

        allow_pay_card : typing.Optional[bool]

        allow_pay_invoice : typing.Optional[bool]

        allow_confirmation_pay_card : typing.Optional[bool]

        allow_confirmation_pay_invoice : typing.Optional[bool]

        allowed_immediate_payment_types : typing.Optional[typing.Sequence[str]]

        allow_consignee : typing.Optional[bool]

        allow_letter_of_credit : typing.Optional[bool]

        allow_user_claim : typing.Optional[bool]

        allow_policy_modify_tech_fee : typing.Optional[bool]

        users : typing.Optional[typing.Sequence[User]]

        parent_id : typing.Optional[str]

        stripe_account_id : typing.Optional[str]

        external_reference : typing.Optional[str]

        reference_prefix : typing.Optional[str]

        public_url : typing.Optional[str]

        public_date_format : typing.Optional[str]

        public_locale : typing.Optional[str]

        allow_refer_accepted : typing.Optional[bool]

        claim_template_id : typing.Optional[str]

        last_invoiced_at : typing.Optional[str]

        invoice_customer_id : typing.Optional[str]

        billing_address : typing.Optional[str]

        billing_email : typing.Optional[str]

        contact_email : typing.Optional[str]

        hide_zero_values : typing.Optional[bool]

        street : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postcode : typing.Optional[str]

        country : typing.Optional[str]

        formatted : typing.Optional[str]

        tax_ruleset_id : typing.Optional[str]

        descendants : typing.Optional[typing.Sequence[str]]

        allowed_address_types : typing.Optional[typing.Sequence[OrganizationFormDtoCreationAllowedAddressTypesItem]]

        additional_fields : typing.Optional[typing.Sequence[OrganizationFormDtoCreationAdditionalFieldsItem]]

        enforce_tracking_code : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationFormDto]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations",
            method="POST",
            json={
                "id": id,
                "name": name,
                "allowQuotation": allow_quotation,
                "allowPayCard": allow_pay_card,
                "allowPayInvoice": allow_pay_invoice,
                "allowConfirmationPayCard": allow_confirmation_pay_card,
                "allowConfirmationPayInvoice": allow_confirmation_pay_invoice,
                "allowedImmediatePaymentTypes": allowed_immediate_payment_types,
                "allowConsignee": allow_consignee,
                "allowLetterOfCredit": allow_letter_of_credit,
                "allowUserClaim": allow_user_claim,
                "allowPolicyModifyTechFee": allow_policy_modify_tech_fee,
                "type": type,
                "users": convert_and_respect_annotation_metadata(
                    object_=users, annotation=typing.Sequence[User], direction="write"
                ),
                "parentId": parent_id,
                "stripeAccountId": stripe_account_id,
                "externalReference": external_reference,
                "referencePrefix": reference_prefix,
                "publicUrl": public_url,
                "publicDateFormat": public_date_format,
                "publicLocale": public_locale,
                "allowReferrals": allow_referrals,
                "allowReferAccepted": allow_refer_accepted,
                "allowConfirm": allow_confirm,
                "allowModifyBookingFee": allow_modify_booking_fee,
                "allowBeneficiary": allow_beneficiary,
                "allowMultiCommodity": allow_multi_commodity,
                "allowClaims": allow_claims,
                "claimTemplateId": claim_template_id,
                "lastInvoicedAt": last_invoiced_at,
                "invoiceCustomerId": invoice_customer_id,
                "billingAddress": billing_address,
                "billingEmail": billing_email,
                "requireNotification": require_notification,
                "notificationMethod": notification_method,
                "contactEmail": contact_email,
                "hideCosts": hide_costs,
                "costBreakdown": cost_breakdown,
                "hideZeroValues": hide_zero_values,
                "requireConfirmation": require_confirmation,
                "street": street,
                "city": city,
                "state": state,
                "postcode": postcode,
                "country": country,
                "formatted": formatted,
                "taxRulesetId": tax_ruleset_id,
                "descendants": descendants,
                "allowedAddressTypes": allowed_address_types,
                "additionalFields": convert_and_respect_annotation_metadata(
                    object_=additional_fields,
                    annotation=typing.Sequence[OrganizationFormDtoCreationAdditionalFieldsItem],
                    direction="write",
                ),
                "enforceTrackingCode": enforce_tracking_code,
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
                    OrganizationFormDto,
                    parse_obj_as(
                        type_=OrganizationFormDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_fetch_chart(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrganizationChartDto]:
        """
        Fetches organization hierarchy chart

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationChartDto]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/chart",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationChartDto,
                    parse_obj_as(
                        type_=OrganizationChartDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_fetch_all(
        self,
        *,
        skip: typing.Optional[float] = None,
        take: typing.Optional[float] = None,
        relations: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[OrganizationDto]]:
        """
        Parameters
        ----------
        skip : typing.Optional[float]

        take : typing.Optional[float]

        relations : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        order : typing.Optional[typing.Dict[str, typing.Any]]

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OrganizationDto]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/find",
            method="GET",
            params={
                "skip": skip,
                "take": take,
                "relations": relations,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_find_by_ids(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[OrganizationDtoSystem]]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OrganizationDtoSystem]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/find/ids",
            method="GET",
            params={
                "ids": ids,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationDtoSystem],
                    parse_obj_as(
                        type_=typing.List[OrganizationDtoSystem],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_list_all(
        self,
        *,
        skip: typing.Optional[float] = None,
        take: typing.Optional[float] = None,
        relations: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[OrganizationNameDto]]:
        """
        Parameters
        ----------
        skip : typing.Optional[float]

        take : typing.Optional[float]

        relations : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        order : typing.Optional[typing.Dict[str, typing.Any]]

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OrganizationNameDto]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/v2/user/organizations/list",
            method="GET",
            params={
                "skip": skip,
                "take": take,
                "relations": relations,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationNameDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationNameDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_fetch_endorsements(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationsFetchEndorsementsResponse]:
        """
        Parameters
        ----------
        id : str

        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationsFetchEndorsementsResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/endorsements",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "globalFilter": global_filter,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationsFetchEndorsementsResponse,
                    parse_obj_as(
                        type_=OrganizationsFetchEndorsementsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Organization]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Organization]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Organization,
                    parse_obj_as(
                        type_=Organization,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_soft_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[bool]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_update(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        allow_quotation: typing.Optional[bool] = OMIT,
        allow_pay_card: typing.Optional[bool] = OMIT,
        allow_pay_invoice: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_card: typing.Optional[bool] = OMIT,
        allow_confirmation_pay_invoice: typing.Optional[bool] = OMIT,
        allowed_immediate_payment_types: typing.Optional[typing.Sequence[str]] = OMIT,
        allow_consignee: typing.Optional[bool] = OMIT,
        allow_letter_of_credit: typing.Optional[bool] = OMIT,
        allow_user_claim: typing.Optional[bool] = OMIT,
        allow_policy_modify_tech_fee: typing.Optional[bool] = OMIT,
        type: typing.Optional[float] = OMIT,
        users: typing.Optional[typing.Sequence[User]] = OMIT,
        parent_id: typing.Optional[str] = OMIT,
        stripe_account_id: typing.Optional[str] = OMIT,
        external_reference: typing.Optional[str] = OMIT,
        reference_prefix: typing.Optional[str] = OMIT,
        public_url: typing.Optional[str] = OMIT,
        public_date_format: typing.Optional[str] = OMIT,
        public_locale: typing.Optional[str] = OMIT,
        allow_referrals: typing.Optional[bool] = OMIT,
        allow_refer_accepted: typing.Optional[bool] = OMIT,
        allow_confirm: typing.Optional[bool] = OMIT,
        allow_modify_booking_fee: typing.Optional[bool] = OMIT,
        allow_beneficiary: typing.Optional[bool] = OMIT,
        allow_multi_commodity: typing.Optional[bool] = OMIT,
        allow_claims: typing.Optional[bool] = OMIT,
        claim_template_id: typing.Optional[str] = OMIT,
        last_invoiced_at: typing.Optional[str] = OMIT,
        invoice_customer_id: typing.Optional[str] = OMIT,
        billing_address: typing.Optional[str] = OMIT,
        billing_email: typing.Optional[str] = OMIT,
        require_notification: typing.Optional[bool] = OMIT,
        notification_method: typing.Optional[float] = OMIT,
        contact_email: typing.Optional[str] = OMIT,
        hide_costs: typing.Optional[bool] = OMIT,
        cost_breakdown: typing.Optional[OrganizationFormDtoUpdateCostBreakdown] = OMIT,
        hide_zero_values: typing.Optional[bool] = OMIT,
        require_confirmation: typing.Optional[bool] = OMIT,
        street: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postcode: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        formatted: typing.Optional[str] = OMIT,
        tax_ruleset_id: typing.Optional[str] = OMIT,
        descendants: typing.Optional[typing.Sequence[str]] = OMIT,
        allowed_address_types: typing.Optional[
            typing.Sequence[OrganizationFormDtoUpdateAllowedAddressTypesItem]
        ] = OMIT,
        additional_fields: typing.Optional[typing.Sequence[OrganizationFormDtoUpdateAdditionalFieldsItem]] = OMIT,
        enforce_tracking_code: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationFormDto]:
        """
        Parameters
        ----------
        id_path_param : str

        id : typing.Optional[str]

        name : typing.Optional[str]

        allow_quotation : typing.Optional[bool]

        allow_pay_card : typing.Optional[bool]

        allow_pay_invoice : typing.Optional[bool]

        allow_confirmation_pay_card : typing.Optional[bool]

        allow_confirmation_pay_invoice : typing.Optional[bool]

        allowed_immediate_payment_types : typing.Optional[typing.Sequence[str]]

        allow_consignee : typing.Optional[bool]

        allow_letter_of_credit : typing.Optional[bool]

        allow_user_claim : typing.Optional[bool]

        allow_policy_modify_tech_fee : typing.Optional[bool]

        type : typing.Optional[float]

        users : typing.Optional[typing.Sequence[User]]

        parent_id : typing.Optional[str]

        stripe_account_id : typing.Optional[str]

        external_reference : typing.Optional[str]

        reference_prefix : typing.Optional[str]

        public_url : typing.Optional[str]

        public_date_format : typing.Optional[str]

        public_locale : typing.Optional[str]

        allow_referrals : typing.Optional[bool]

        allow_refer_accepted : typing.Optional[bool]

        allow_confirm : typing.Optional[bool]

        allow_modify_booking_fee : typing.Optional[bool]

        allow_beneficiary : typing.Optional[bool]

        allow_multi_commodity : typing.Optional[bool]

        allow_claims : typing.Optional[bool]

        claim_template_id : typing.Optional[str]

        last_invoiced_at : typing.Optional[str]

        invoice_customer_id : typing.Optional[str]

        billing_address : typing.Optional[str]

        billing_email : typing.Optional[str]

        require_notification : typing.Optional[bool]

        notification_method : typing.Optional[float]

        contact_email : typing.Optional[str]

        hide_costs : typing.Optional[bool]

        cost_breakdown : typing.Optional[OrganizationFormDtoUpdateCostBreakdown]

        hide_zero_values : typing.Optional[bool]

        require_confirmation : typing.Optional[bool]

        street : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postcode : typing.Optional[str]

        country : typing.Optional[str]

        formatted : typing.Optional[str]

        tax_ruleset_id : typing.Optional[str]

        descendants : typing.Optional[typing.Sequence[str]]

        allowed_address_types : typing.Optional[typing.Sequence[OrganizationFormDtoUpdateAllowedAddressTypesItem]]

        additional_fields : typing.Optional[typing.Sequence[OrganizationFormDtoUpdateAdditionalFieldsItem]]

        enforce_tracking_code : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationFormDto]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "name": name,
                "allowQuotation": allow_quotation,
                "allowPayCard": allow_pay_card,
                "allowPayInvoice": allow_pay_invoice,
                "allowConfirmationPayCard": allow_confirmation_pay_card,
                "allowConfirmationPayInvoice": allow_confirmation_pay_invoice,
                "allowedImmediatePaymentTypes": allowed_immediate_payment_types,
                "allowConsignee": allow_consignee,
                "allowLetterOfCredit": allow_letter_of_credit,
                "allowUserClaim": allow_user_claim,
                "allowPolicyModifyTechFee": allow_policy_modify_tech_fee,
                "type": type,
                "users": convert_and_respect_annotation_metadata(
                    object_=users, annotation=typing.Sequence[User], direction="write"
                ),
                "parentId": parent_id,
                "stripeAccountId": stripe_account_id,
                "externalReference": external_reference,
                "referencePrefix": reference_prefix,
                "publicUrl": public_url,
                "publicDateFormat": public_date_format,
                "publicLocale": public_locale,
                "allowReferrals": allow_referrals,
                "allowReferAccepted": allow_refer_accepted,
                "allowConfirm": allow_confirm,
                "allowModifyBookingFee": allow_modify_booking_fee,
                "allowBeneficiary": allow_beneficiary,
                "allowMultiCommodity": allow_multi_commodity,
                "allowClaims": allow_claims,
                "claimTemplateId": claim_template_id,
                "lastInvoicedAt": last_invoiced_at,
                "invoiceCustomerId": invoice_customer_id,
                "billingAddress": billing_address,
                "billingEmail": billing_email,
                "requireNotification": require_notification,
                "notificationMethod": notification_method,
                "contactEmail": contact_email,
                "hideCosts": hide_costs,
                "costBreakdown": cost_breakdown,
                "hideZeroValues": hide_zero_values,
                "requireConfirmation": require_confirmation,
                "street": street,
                "city": city,
                "state": state,
                "postcode": postcode,
                "country": country,
                "formatted": formatted,
                "taxRulesetId": tax_ruleset_id,
                "descendants": descendants,
                "allowedAddressTypes": allowed_address_types,
                "additionalFields": convert_and_respect_annotation_metadata(
                    object_=additional_fields,
                    annotation=typing.Sequence[OrganizationFormDtoUpdateAdditionalFieldsItem],
                    direction="write",
                ),
                "enforceTrackingCode": enforce_tracking_code,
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
                    OrganizationFormDto,
                    parse_obj_as(
                        type_=OrganizationFormDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get_stripe_account(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/stripe-account",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get_values_from_tree(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/closure-values",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_fetch_organization_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[OrganizationPolicyDto]]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OrganizationPolicyDto]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/policies",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationPolicyDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationPolicyDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get_with_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrganizationFormDto]:
        """
        Returns detailed information for an organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationFormDto]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/details",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationFormDto,
                    parse_obj_as(
                        type_=OrganizationFormDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_fetch_api_tokens(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        per_page: typing.Optional[float] = None,
        global_filter: typing.Optional[str] = None,
        order: typing.Optional[typing.Dict[str, typing.Any]] = None,
        where: typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrganizationsFetchApiTokensResponse]:
        """
        Parameters
        ----------
        id : str

        page : typing.Optional[float]
            Index of page

        per_page : typing.Optional[float]
            Page size

        global_filter : typing.Optional[str]
            Global filter of filterable fields

        order : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm order

        where : typing.Optional[typing.Union[WhereFilter, typing.Sequence[WhereFilter]]]
            Stringified TypeOrm where query

        select : typing.Optional[typing.Dict[str, typing.Any]]
            Stringified TypeOrm select query

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationsFetchApiTokensResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/api-tokens",
            method="GET",
            params={
                "page": page,
                "perPage": per_page,
                "globalFilter": global_filter,
                "order": order,
                "where": where,
                "select": select,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationsFetchApiTokensResponse,
                    parse_obj_as(
                        type_=OrganizationsFetchApiTokensResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get_public_setup(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PublicSetupResponse]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PublicSetupResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/setup",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PublicSetupResponse,
                    parse_obj_as(
                        type_=PublicSetupResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get_descendant_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/descendantIds",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get_name(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrganizationNameDto]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationNameDto]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/name",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrganizationNameDto,
                    parse_obj_as(
                        type_=OrganizationNameDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_get_insured_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[str]]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[str]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/insured-ids",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[str],
                    parse_obj_as(
                        type_=typing.List[str],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_fetch_insurers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[OrganizationNameDto]]:
        """
        Returns list of insurers assigned for requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OrganizationNameDto]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/insurers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationNameDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationNameDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_update_insurers(
        self, id: str, *, insurer_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrganizationInsurersDto]:
        """
        Update list of insurers assigned for organization

        Parameters
        ----------
        id : str

        insurer_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrganizationInsurersDto]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/insurers",
            method="POST",
            json={
                "insurerIds": insurer_ids,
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
                    OrganizationInsurersDto,
                    parse_obj_as(
                        type_=OrganizationInsurersDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_fetch_assigned_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[OrganizationPolicyFormDto]]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OrganizationPolicyFormDto]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/assigned-policies",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[OrganizationPolicyFormDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationPolicyFormDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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

    async def organizations_assign_policies(
        self,
        id: str,
        *,
        policies: typing.Sequence[OrganizationPolicyFormDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[OrganizationPolicyDto]]:
        """
        Assign policies for requested organization

        Parameters
        ----------
        id : str

        policies : typing.Sequence[OrganizationPolicyFormDto]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[OrganizationPolicyDto]]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/v2/user/organizations/{encode_path_param(id)}/assigned-policies",
            method="POST",
            json={
                "policies": convert_and_respect_annotation_metadata(
                    object_=policies, annotation=typing.Sequence[OrganizationPolicyFormDto], direction="write"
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
                    typing.List[OrganizationPolicyDto],
                    parse_obj_as(
                        type_=typing.List[OrganizationPolicyDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Unauthorized,
                        parse_obj_as(
                            type_=Unauthorized,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        Forbidden,
                        parse_obj_as(
                            type_=Forbidden,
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
