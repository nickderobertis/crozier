

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.business_entity import BusinessEntity
from ..types.capabilities_list import CapabilitiesList
from ..types.country_code import CountryCode
from ..types.create_referral_data_response import CreateReferralDataResponse
from ..types.dependent_process_list import DependentProcessList
from ..types.email_address import EmailAddress
from ..types.financial_instruments import FinancialInstruments
from ..types.individual_owner_list import IndividualOwnerList
from ..types.language import Language
from ..types.legal_consent_list import LegalConsentList
from ..types.operation_list import OperationList
from ..types.partner_config_override import PartnerConfigOverride
from ..types.payout_attributes import PayoutAttributes
from ..types.product_list import ProductList
from ..types.referral_data_response import ReferralDataResponse
from .raw_client import AsyncRawPartnerReferralsClient, RawPartnerReferralsClient


OMIT = typing.cast(typing.Any, ...)


class PartnerReferralsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPartnerReferralsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPartnerReferralsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPartnerReferralsClient
        """
        return self._raw_client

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
    ) -> CreateReferralDataResponse:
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
        CreateReferralDataResponse
            A successful request returns the HTTP `201 Created` status code and a JSON response body that contains a [HATEOAS link](/docs/api/overview/#hateoas-links) to show the referral data and an `action_url` to which you redirect the customer in a browser to complete the signup process. The `partner_referral_id` token is appended to the URL.

        Examples
        --------
        from fern import (
            FernApi,
            LegalConsent,
            LegalConsentType,
            Operation,
            OperationOperation,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.partner_referrals.create(
            operations=[
                Operation(
                    operation=OperationOperation.API_INTEGRATION,
                )
            ],
            legal_consents=[
                LegalConsent(
                    type=LegalConsentType.SHARE_DATA_CONSENT,
                    granted=True,
                )
            ],
        )
        """
        _response = self._raw_client.create(
            operations=operations,
            legal_consents=legal_consents,
            email=email,
            preferred_language_code=preferred_language_code,
            tracking_id=tracking_id,
            partner_config_override=partner_config_override,
            financial_instruments=financial_instruments,
            products=products,
            capabilities=capabilities,
            outside_process_dependencies=outside_process_dependencies,
            payout_attributes=payout_attributes,
            legal_country_code=legal_country_code,
            individual_owners=individual_owners,
            business_entity=business_entity,
            request_options=request_options,
        )
        return _response.data

    def read(
        self, partner_referral_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReferralDataResponse:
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
        ReferralDataResponse
            A successful request returns the HTTP `200 OK` status code and a JSON response body that shows referral data.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.partner_referrals.read(
            partner_referral_id="partner_referral_id",
        )
        """
        _response = self._raw_client.read(partner_referral_id, request_options=request_options)
        return _response.data


class AsyncPartnerReferralsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPartnerReferralsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPartnerReferralsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPartnerReferralsClient
        """
        return self._raw_client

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
    ) -> CreateReferralDataResponse:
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
        CreateReferralDataResponse
            A successful request returns the HTTP `201 Created` status code and a JSON response body that contains a [HATEOAS link](/docs/api/overview/#hateoas-links) to show the referral data and an `action_url` to which you redirect the customer in a browser to complete the signup process. The `partner_referral_id` token is appended to the URL.

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            LegalConsent,
            LegalConsentType,
            Operation,
            OperationOperation,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.partner_referrals.create(
                operations=[
                    Operation(
                        operation=OperationOperation.API_INTEGRATION,
                    )
                ],
                legal_consents=[
                    LegalConsent(
                        type=LegalConsentType.SHARE_DATA_CONSENT,
                        granted=True,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            operations=operations,
            legal_consents=legal_consents,
            email=email,
            preferred_language_code=preferred_language_code,
            tracking_id=tracking_id,
            partner_config_override=partner_config_override,
            financial_instruments=financial_instruments,
            products=products,
            capabilities=capabilities,
            outside_process_dependencies=outside_process_dependencies,
            payout_attributes=payout_attributes,
            legal_country_code=legal_country_code,
            individual_owners=individual_owners,
            business_entity=business_entity,
            request_options=request_options,
        )
        return _response.data

    async def read(
        self, partner_referral_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReferralDataResponse:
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
        ReferralDataResponse
            A successful request returns the HTTP `200 OK` status code and a JSON response body that shows referral data.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.partner_referrals.read(
                partner_referral_id="partner_referral_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read(partner_referral_id, request_options=request_options)
        return _response.data
