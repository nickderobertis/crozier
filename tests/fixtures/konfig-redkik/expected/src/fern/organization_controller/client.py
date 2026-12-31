

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from ..types.user import User
from ..types.where_filter import WhereFilter
from .raw_client import AsyncRawOrganizationControllerClient, RawOrganizationControllerClient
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


OMIT = typing.cast(typing.Any, ...)


class OrganizationControllerClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrganizationControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrganizationControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrganizationControllerClient
        """
        return self._raw_client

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
    ) -> OrganizationsFetchResponse:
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
        OrganizationsFetchResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch()
        """
        _response = self._raw_client.organizations_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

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
    ) -> OrganizationFormDto:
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
        OrganizationFormDto
            Success

        Examples
        --------
        from fern.organization_controller import (
            OrganizationFormDtoCreationCostBreakdown,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_create(
            name="name",
            allow_quotation=True,
            type=1.1,
            allow_referrals=True,
            allow_confirm=True,
            allow_modify_booking_fee=True,
            allow_beneficiary=True,
            allow_multi_commodity=True,
            allow_claims=True,
            require_notification=True,
            notification_method=1.1,
            hide_costs=True,
            cost_breakdown=OrganizationFormDtoCreationCostBreakdown.NONE,
            require_confirmation=True,
        )
        """
        _response = self._raw_client.organizations_create(
            name=name,
            allow_quotation=allow_quotation,
            type=type,
            allow_referrals=allow_referrals,
            allow_confirm=allow_confirm,
            allow_modify_booking_fee=allow_modify_booking_fee,
            allow_beneficiary=allow_beneficiary,
            allow_multi_commodity=allow_multi_commodity,
            allow_claims=allow_claims,
            require_notification=require_notification,
            notification_method=notification_method,
            hide_costs=hide_costs,
            cost_breakdown=cost_breakdown,
            require_confirmation=require_confirmation,
            id=id,
            allow_pay_card=allow_pay_card,
            allow_pay_invoice=allow_pay_invoice,
            allow_confirmation_pay_card=allow_confirmation_pay_card,
            allow_confirmation_pay_invoice=allow_confirmation_pay_invoice,
            allowed_immediate_payment_types=allowed_immediate_payment_types,
            allow_consignee=allow_consignee,
            allow_letter_of_credit=allow_letter_of_credit,
            allow_user_claim=allow_user_claim,
            allow_policy_modify_tech_fee=allow_policy_modify_tech_fee,
            users=users,
            parent_id=parent_id,
            stripe_account_id=stripe_account_id,
            external_reference=external_reference,
            reference_prefix=reference_prefix,
            public_url=public_url,
            public_date_format=public_date_format,
            public_locale=public_locale,
            allow_refer_accepted=allow_refer_accepted,
            claim_template_id=claim_template_id,
            last_invoiced_at=last_invoiced_at,
            invoice_customer_id=invoice_customer_id,
            billing_address=billing_address,
            billing_email=billing_email,
            contact_email=contact_email,
            hide_zero_values=hide_zero_values,
            street=street,
            city=city,
            state=state,
            postcode=postcode,
            country=country,
            formatted=formatted,
            tax_ruleset_id=tax_ruleset_id,
            descendants=descendants,
            allowed_address_types=allowed_address_types,
            additional_fields=additional_fields,
            enforce_tracking_code=enforce_tracking_code,
            request_options=request_options,
        )
        return _response.data

    def organizations_fetch_chart(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationChartDto:
        """
        Fetches organization hierarchy chart

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationChartDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch_chart()
        """
        _response = self._raw_client.organizations_fetch_chart(request_options=request_options)
        return _response.data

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
    ) -> typing.List[OrganizationDto]:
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
        typing.List[OrganizationDto]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch_all()
        """
        _response = self._raw_client.organizations_fetch_all(
            skip=skip,
            take=take,
            relations=relations,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    def organizations_find_by_ids(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OrganizationDtoSystem]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationDtoSystem]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_find_by_ids()
        """
        _response = self._raw_client.organizations_find_by_ids(ids=ids, select=select, request_options=request_options)
        return _response.data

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
    ) -> typing.List[OrganizationNameDto]:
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
        typing.List[OrganizationNameDto]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_list_all()
        """
        _response = self._raw_client.organizations_list_all(
            skip=skip,
            take=take,
            relations=relations,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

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
    ) -> OrganizationsFetchEndorsementsResponse:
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
        OrganizationsFetchEndorsementsResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch_endorsements(
            id="id",
        )
        """
        _response = self._raw_client.organizations_fetch_endorsements(
            id,
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    def organizations_get(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Organization:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Organization
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get(id, request_options=request_options)
        return _response.data

    def organizations_soft_delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_soft_delete(
            id="id",
        )
        """
        _response = self._raw_client.organizations_soft_delete(id, request_options=request_options)
        return _response.data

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
    ) -> OrganizationFormDto:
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
        OrganizationFormDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_update(
            id_path_param="id",
        )
        """
        _response = self._raw_client.organizations_update(
            id_path_param,
            id=id,
            name=name,
            allow_quotation=allow_quotation,
            allow_pay_card=allow_pay_card,
            allow_pay_invoice=allow_pay_invoice,
            allow_confirmation_pay_card=allow_confirmation_pay_card,
            allow_confirmation_pay_invoice=allow_confirmation_pay_invoice,
            allowed_immediate_payment_types=allowed_immediate_payment_types,
            allow_consignee=allow_consignee,
            allow_letter_of_credit=allow_letter_of_credit,
            allow_user_claim=allow_user_claim,
            allow_policy_modify_tech_fee=allow_policy_modify_tech_fee,
            type=type,
            users=users,
            parent_id=parent_id,
            stripe_account_id=stripe_account_id,
            external_reference=external_reference,
            reference_prefix=reference_prefix,
            public_url=public_url,
            public_date_format=public_date_format,
            public_locale=public_locale,
            allow_referrals=allow_referrals,
            allow_refer_accepted=allow_refer_accepted,
            allow_confirm=allow_confirm,
            allow_modify_booking_fee=allow_modify_booking_fee,
            allow_beneficiary=allow_beneficiary,
            allow_multi_commodity=allow_multi_commodity,
            allow_claims=allow_claims,
            claim_template_id=claim_template_id,
            last_invoiced_at=last_invoiced_at,
            invoice_customer_id=invoice_customer_id,
            billing_address=billing_address,
            billing_email=billing_email,
            require_notification=require_notification,
            notification_method=notification_method,
            contact_email=contact_email,
            hide_costs=hide_costs,
            cost_breakdown=cost_breakdown,
            hide_zero_values=hide_zero_values,
            require_confirmation=require_confirmation,
            street=street,
            city=city,
            state=state,
            postcode=postcode,
            country=country,
            formatted=formatted,
            tax_ruleset_id=tax_ruleset_id,
            descendants=descendants,
            allowed_address_types=allowed_address_types,
            additional_fields=additional_fields,
            enforce_tracking_code=enforce_tracking_code,
            request_options=request_options,
        )
        return _response.data

    def organizations_get_stripe_account(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get_stripe_account(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_stripe_account(id, request_options=request_options)
        return _response.data

    def organizations_get_values_from_tree(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get_values_from_tree(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_values_from_tree(id, request_options=request_options)
        return _response.data

    def organizations_fetch_organization_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationPolicyDto]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationPolicyDto]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch_organization_policies(
            id="id",
        )
        """
        _response = self._raw_client.organizations_fetch_organization_policies(id, request_options=request_options)
        return _response.data

    def organizations_get_with_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationFormDto:
        """
        Returns detailed information for an organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationFormDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get_with_details(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_with_details(id, request_options=request_options)
        return _response.data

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
    ) -> OrganizationsFetchApiTokensResponse:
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
        OrganizationsFetchApiTokensResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch_api_tokens(
            id="id",
        )
        """
        _response = self._raw_client.organizations_fetch_api_tokens(
            id,
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    def organizations_get_public_setup(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicSetupResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicSetupResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get_public_setup(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_public_setup(id, request_options=request_options)
        return _response.data

    def organizations_get_descendant_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get_descendant_ids(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_descendant_ids(id, request_options=request_options)
        return _response.data

    def organizations_get_name(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationNameDto:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationNameDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get_name(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_name(id, request_options=request_options)
        return _response.data

    def organizations_get_insured_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_get_insured_ids(
            id="id",
        )
        """
        _response = self._raw_client.organizations_get_insured_ids(id, request_options=request_options)
        return _response.data

    def organizations_fetch_insurers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationNameDto]:
        """
        Returns list of insurers assigned for requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationNameDto]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch_insurers(
            id="id",
        )
        """
        _response = self._raw_client.organizations_fetch_insurers(id, request_options=request_options)
        return _response.data

    def organizations_update_insurers(
        self, id: str, *, insurer_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationInsurersDto:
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
        OrganizationInsurersDto
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_update_insurers(
            id="id",
            insurer_ids=["insurerIds"],
        )
        """
        _response = self._raw_client.organizations_update_insurers(
            id, insurer_ids=insurer_ids, request_options=request_options
        )
        return _response.data

    def organizations_fetch_assigned_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationPolicyFormDto]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationPolicyFormDto]
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_fetch_assigned_policies(
            id="id",
        )
        """
        _response = self._raw_client.organizations_fetch_assigned_policies(id, request_options=request_options)
        return _response.data

    def organizations_assign_policies(
        self,
        id: str,
        *,
        policies: typing.Sequence[OrganizationPolicyFormDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OrganizationPolicyDto]:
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
        typing.List[OrganizationPolicyDto]
            Success

        Examples
        --------
        from fern import FernApi, OrganizationPolicyFormDto

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.organization_controller.organizations_assign_policies(
            id="id",
            policies=[
                OrganizationPolicyFormDto(
                    policy_id="policyId",
                )
            ],
        )
        """
        _response = self._raw_client.organizations_assign_policies(
            id, policies=policies, request_options=request_options
        )
        return _response.data


class AsyncOrganizationControllerClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrganizationControllerClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrganizationControllerClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrganizationControllerClient
        """
        return self._raw_client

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
    ) -> OrganizationsFetchResponse:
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
        OrganizationsFetchResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch()


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch(
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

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
    ) -> OrganizationFormDto:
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
        OrganizationFormDto
            Success

        Examples
        --------
        import asyncio

        from fern.organization_controller import (
            OrganizationFormDtoCreationCostBreakdown,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_create(
                name="name",
                allow_quotation=True,
                type=1.1,
                allow_referrals=True,
                allow_confirm=True,
                allow_modify_booking_fee=True,
                allow_beneficiary=True,
                allow_multi_commodity=True,
                allow_claims=True,
                require_notification=True,
                notification_method=1.1,
                hide_costs=True,
                cost_breakdown=OrganizationFormDtoCreationCostBreakdown.NONE,
                require_confirmation=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_create(
            name=name,
            allow_quotation=allow_quotation,
            type=type,
            allow_referrals=allow_referrals,
            allow_confirm=allow_confirm,
            allow_modify_booking_fee=allow_modify_booking_fee,
            allow_beneficiary=allow_beneficiary,
            allow_multi_commodity=allow_multi_commodity,
            allow_claims=allow_claims,
            require_notification=require_notification,
            notification_method=notification_method,
            hide_costs=hide_costs,
            cost_breakdown=cost_breakdown,
            require_confirmation=require_confirmation,
            id=id,
            allow_pay_card=allow_pay_card,
            allow_pay_invoice=allow_pay_invoice,
            allow_confirmation_pay_card=allow_confirmation_pay_card,
            allow_confirmation_pay_invoice=allow_confirmation_pay_invoice,
            allowed_immediate_payment_types=allowed_immediate_payment_types,
            allow_consignee=allow_consignee,
            allow_letter_of_credit=allow_letter_of_credit,
            allow_user_claim=allow_user_claim,
            allow_policy_modify_tech_fee=allow_policy_modify_tech_fee,
            users=users,
            parent_id=parent_id,
            stripe_account_id=stripe_account_id,
            external_reference=external_reference,
            reference_prefix=reference_prefix,
            public_url=public_url,
            public_date_format=public_date_format,
            public_locale=public_locale,
            allow_refer_accepted=allow_refer_accepted,
            claim_template_id=claim_template_id,
            last_invoiced_at=last_invoiced_at,
            invoice_customer_id=invoice_customer_id,
            billing_address=billing_address,
            billing_email=billing_email,
            contact_email=contact_email,
            hide_zero_values=hide_zero_values,
            street=street,
            city=city,
            state=state,
            postcode=postcode,
            country=country,
            formatted=formatted,
            tax_ruleset_id=tax_ruleset_id,
            descendants=descendants,
            allowed_address_types=allowed_address_types,
            additional_fields=additional_fields,
            enforce_tracking_code=enforce_tracking_code,
            request_options=request_options,
        )
        return _response.data

    async def organizations_fetch_chart(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationChartDto:
        """
        Fetches organization hierarchy chart

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationChartDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch_chart()


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch_chart(request_options=request_options)
        return _response.data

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
    ) -> typing.List[OrganizationDto]:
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
        typing.List[OrganizationDto]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch_all()


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch_all(
            skip=skip,
            take=take,
            relations=relations,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    async def organizations_find_by_ids(
        self,
        *,
        ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        select: typing.Optional[typing.Dict[str, typing.Any]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OrganizationDtoSystem]:
        """
        Parameters
        ----------
        ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]

        select : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationDtoSystem]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_find_by_ids()


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_find_by_ids(
            ids=ids, select=select, request_options=request_options
        )
        return _response.data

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
    ) -> typing.List[OrganizationNameDto]:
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
        typing.List[OrganizationNameDto]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_list_all()


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_list_all(
            skip=skip,
            take=take,
            relations=relations,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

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
    ) -> OrganizationsFetchEndorsementsResponse:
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
        OrganizationsFetchEndorsementsResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch_endorsements(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch_endorsements(
            id,
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    async def organizations_get(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Organization:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Organization
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get(id, request_options=request_options)
        return _response.data

    async def organizations_soft_delete(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_soft_delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_soft_delete(id, request_options=request_options)
        return _response.data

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
    ) -> OrganizationFormDto:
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
        OrganizationFormDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_update(
                id_path_param="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_update(
            id_path_param,
            id=id,
            name=name,
            allow_quotation=allow_quotation,
            allow_pay_card=allow_pay_card,
            allow_pay_invoice=allow_pay_invoice,
            allow_confirmation_pay_card=allow_confirmation_pay_card,
            allow_confirmation_pay_invoice=allow_confirmation_pay_invoice,
            allowed_immediate_payment_types=allowed_immediate_payment_types,
            allow_consignee=allow_consignee,
            allow_letter_of_credit=allow_letter_of_credit,
            allow_user_claim=allow_user_claim,
            allow_policy_modify_tech_fee=allow_policy_modify_tech_fee,
            type=type,
            users=users,
            parent_id=parent_id,
            stripe_account_id=stripe_account_id,
            external_reference=external_reference,
            reference_prefix=reference_prefix,
            public_url=public_url,
            public_date_format=public_date_format,
            public_locale=public_locale,
            allow_referrals=allow_referrals,
            allow_refer_accepted=allow_refer_accepted,
            allow_confirm=allow_confirm,
            allow_modify_booking_fee=allow_modify_booking_fee,
            allow_beneficiary=allow_beneficiary,
            allow_multi_commodity=allow_multi_commodity,
            allow_claims=allow_claims,
            claim_template_id=claim_template_id,
            last_invoiced_at=last_invoiced_at,
            invoice_customer_id=invoice_customer_id,
            billing_address=billing_address,
            billing_email=billing_email,
            require_notification=require_notification,
            notification_method=notification_method,
            contact_email=contact_email,
            hide_costs=hide_costs,
            cost_breakdown=cost_breakdown,
            hide_zero_values=hide_zero_values,
            require_confirmation=require_confirmation,
            street=street,
            city=city,
            state=state,
            postcode=postcode,
            country=country,
            formatted=formatted,
            tax_ruleset_id=tax_ruleset_id,
            descendants=descendants,
            allowed_address_types=allowed_address_types,
            additional_fields=additional_fields,
            enforce_tracking_code=enforce_tracking_code,
            request_options=request_options,
        )
        return _response.data

    async def organizations_get_stripe_account(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get_stripe_account(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_stripe_account(id, request_options=request_options)
        return _response.data

    async def organizations_get_values_from_tree(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get_values_from_tree(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_values_from_tree(id, request_options=request_options)
        return _response.data

    async def organizations_fetch_organization_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationPolicyDto]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationPolicyDto]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch_organization_policies(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch_organization_policies(
            id, request_options=request_options
        )
        return _response.data

    async def organizations_get_with_details(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationFormDto:
        """
        Returns detailed information for an organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationFormDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get_with_details(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_with_details(id, request_options=request_options)
        return _response.data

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
    ) -> OrganizationsFetchApiTokensResponse:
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
        OrganizationsFetchApiTokensResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch_api_tokens(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch_api_tokens(
            id,
            page=page,
            per_page=per_page,
            global_filter=global_filter,
            order=order,
            where=where,
            select=select,
            request_options=request_options,
        )
        return _response.data

    async def organizations_get_public_setup(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicSetupResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicSetupResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get_public_setup(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_public_setup(id, request_options=request_options)
        return _response.data

    async def organizations_get_descendant_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get_descendant_ids(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_descendant_ids(id, request_options=request_options)
        return _response.data

    async def organizations_get_name(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationNameDto:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganizationNameDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get_name(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_name(id, request_options=request_options)
        return _response.data

    async def organizations_get_insured_ids(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[str]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_get_insured_ids(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_get_insured_ids(id, request_options=request_options)
        return _response.data

    async def organizations_fetch_insurers(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationNameDto]:
        """
        Returns list of insurers assigned for requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationNameDto]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch_insurers(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch_insurers(id, request_options=request_options)
        return _response.data

    async def organizations_update_insurers(
        self, id: str, *, insurer_ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> OrganizationInsurersDto:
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
        OrganizationInsurersDto
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_update_insurers(
                id="id",
                insurer_ids=["insurerIds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_update_insurers(
            id, insurer_ids=insurer_ids, request_options=request_options
        )
        return _response.data

    async def organizations_fetch_assigned_policies(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[OrganizationPolicyFormDto]:
        """
        Returns the assigned policies of a requested organization

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[OrganizationPolicyFormDto]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_fetch_assigned_policies(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_fetch_assigned_policies(id, request_options=request_options)
        return _response.data

    async def organizations_assign_policies(
        self,
        id: str,
        *,
        policies: typing.Sequence[OrganizationPolicyFormDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[OrganizationPolicyDto]:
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
        typing.List[OrganizationPolicyDto]
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, OrganizationPolicyFormDto

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.organization_controller.organizations_assign_policies(
                id="id",
                policies=[
                    OrganizationPolicyFormDto(
                        policy_id="policyId",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.organizations_assign_policies(
            id, policies=policies, request_options=request_options
        )
        return _response.data
