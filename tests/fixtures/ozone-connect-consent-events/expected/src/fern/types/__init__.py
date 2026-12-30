



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .ae_accepted_authorization_type import AeAcceptedAuthorizationType
    from .ae_account_access_authorization_detail_properties import AeAccountAccessAuthorizationDetailProperties
    from .ae_account_access_authorization_details_properties import AeAccountAccessAuthorizationDetailsProperties
    from .ae_account_access_consent_body import AeAccountAccessConsentBody
    from .ae_account_access_consent_body_data import AeAccountAccessConsentBodyData
    from .ae_account_access_consent_body_meta import AeAccountAccessConsentBodyMeta
    from .ae_account_access_consent_body_subscription import AeAccountAccessConsentBodySubscription
    from .ae_account_access_consent_permission_codes import AeAccountAccessConsentPermissionCodes
    from .ae_account_access_consent_purpose import AeAccountAccessConsentPurpose
    from .ae_account_access_consent_status import AeAccountAccessConsentStatus
    from .ae_account_access_open_finance_billing import AeAccountAccessOpenFinanceBilling
    from .ae_account_access_open_finance_billing_post import AeAccountAccessOpenFinanceBillingPost
    from .ae_account_access_open_finance_billing_post_purpose import AeAccountAccessOpenFinanceBillingPostPurpose
    from .ae_account_access_open_finance_billing_post_user_type import AeAccountAccessOpenFinanceBillingPostUserType
    from .ae_account_access_open_finance_billing_purpose import AeAccountAccessOpenFinanceBillingPurpose
    from .ae_account_access_open_finance_billing_user_type import AeAccountAccessOpenFinanceBillingUserType
    from .ae_account_sub_type_code import AeAccountSubTypeCode
    from .ae_account_type_code import AeAccountTypeCode
    from .ae_active_currency_amount import AeActiveCurrencyAmount
    from .ae_active_or_historic_amount import AeActiveOrHistoricAmount
    from .ae_active_or_historic_currency_code import AeActiveOrHistoricCurrencyCode
    from .ae_additional_account_holder_identifiers import AeAdditionalAccountHolderIdentifiers
    from .ae_additional_account_holder_identifiers_item import AeAdditionalAccountHolderIdentifiersItem
    from .ae_address import AeAddress
    from .ae_address_item import AeAddressItem
    from .ae_address_item_address_type import AeAddressItemAddressType
    from .ae_address_item_country_sub_division import AeAddressItemCountrySubDivision
    from .ae_address_item_country_sub_division_zero import AeAddressItemCountrySubDivisionZero
    from .ae_amount_and_currency import AeAmountAndCurrency
    from .ae_authorization_expiration_date_time import AeAuthorizationExpirationDateTime
    from .ae_base_consent_id import AeBaseConsentId
    from .ae_charge_bearer_type1code import AeChargeBearerType1Code
    from .ae_charges import AeCharges
    from .ae_charges_item import AeChargesItem
    from .ae_confirmation_of_payee_response import AeConfirmationOfPayeeResponse
    from .ae_consent_expiration_date_time import AeConsentExpirationDateTime
    from .ae_consent_id import AeConsentId
    from .ae_consent_permissions import AeConsentPermissions
    from .ae_consent_permissions_item import AeConsentPermissionsItem
    from .ae_consent_status import AeConsentStatus
    from .ae_creation_date_time import AeCreationDateTime
    from .ae_creditor import AeCreditor
    from .ae_creditor_creditor import AeCreditorCreditor
    from .ae_creditor_creditor_account import AeCreditorCreditorAccount
    from .ae_creditor_creditor_account_type import AeCreditorCreditorAccountType
    from .ae_creditor_creditor_agent import AeCreditorCreditorAgent
    from .ae_creditor_creditor_agent_scheme_name import AeCreditorCreditorAgentSchemeName
    from .ae_creditor_external_account_identification_code import AeCreditorExternalAccountIdentificationCode
    from .ae_creditor_indicators import AeCreditorIndicators
    from .ae_creditor_indicators_merchant_details import AeCreditorIndicatorsMerchantDetails
    from .ae_creditor_indicators_supplementary_data import AeCreditorIndicatorsSupplementaryData
    from .ae_currency_request import AeCurrencyRequest
    from .ae_currency_request_exchange_rate_information import AeCurrencyRequestExchangeRateInformation
    from .ae_currency_request_exchange_rate_information_rate_type import (
        AeCurrencyRequestExchangeRateInformationRateType,
    )
    from .ae_currency_request_instruction_priority import AeCurrencyRequestInstructionPriority
    from .ae_debtor_indicators import AeDebtorIndicators
    from .ae_debtor_indicators_account_risk_indicators import AeDebtorIndicatorsAccountRiskIndicators
    from .ae_debtor_indicators_account_risk_indicators_suspicious_activity import (
        AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity,
    )
    from .ae_debtor_indicators_account_risk_indicators_transaction_history import (
        AeDebtorIndicatorsAccountRiskIndicatorsTransactionHistory,
    )
    from .ae_debtor_indicators_app_information import AeDebtorIndicatorsAppInformation
    from .ae_debtor_indicators_authentication import AeDebtorIndicatorsAuthentication
    from .ae_debtor_indicators_authentication_authentication_channel import (
        AeDebtorIndicatorsAuthenticationAuthenticationChannel,
    )
    from .ae_debtor_indicators_authentication_authentication_flow import (
        AeDebtorIndicatorsAuthenticationAuthenticationFlow,
    )
    from .ae_debtor_indicators_authentication_challenge_outcome import AeDebtorIndicatorsAuthenticationChallengeOutcome
    from .ae_debtor_indicators_authentication_inherence_factor import AeDebtorIndicatorsAuthenticationInherenceFactor
    from .ae_debtor_indicators_authentication_inherence_factor_type import (
        AeDebtorIndicatorsAuthenticationInherenceFactorType,
    )
    from .ae_debtor_indicators_authentication_knowledge_factor import AeDebtorIndicatorsAuthenticationKnowledgeFactor
    from .ae_debtor_indicators_authentication_knowledge_factor_type import (
        AeDebtorIndicatorsAuthenticationKnowledgeFactorType,
    )
    from .ae_debtor_indicators_authentication_possession_factor import AeDebtorIndicatorsAuthenticationPossessionFactor
    from .ae_debtor_indicators_authentication_possession_factor_type import (
        AeDebtorIndicatorsAuthenticationPossessionFactorType,
    )
    from .ae_debtor_indicators_biometric_capabilities import AeDebtorIndicatorsBiometricCapabilities
    from .ae_debtor_indicators_biometric_capabilities_biometric_types_item import (
        AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem,
    )
    from .ae_debtor_indicators_browser_information import AeDebtorIndicatorsBrowserInformation
    from .ae_debtor_indicators_device_information import AeDebtorIndicatorsDeviceInformation
    from .ae_debtor_indicators_device_information_battery_status import AeDebtorIndicatorsDeviceInformationBatteryStatus
    from .ae_debtor_indicators_device_information_binding_status import AeDebtorIndicatorsDeviceInformationBindingStatus
    from .ae_debtor_indicators_device_information_connection_type import (
        AeDebtorIndicatorsDeviceInformationConnectionType,
    )
    from .ae_debtor_indicators_device_information_device_environment_context_item import (
        AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem,
    )
    from .ae_debtor_indicators_device_information_device_manufacturer import (
        AeDebtorIndicatorsDeviceInformationDeviceManufacturer,
    )
    from .ae_debtor_indicators_device_information_device_type import AeDebtorIndicatorsDeviceInformationDeviceType
    from .ae_debtor_indicators_device_information_motion_sensors import AeDebtorIndicatorsDeviceInformationMotionSensors
    from .ae_debtor_indicators_device_information_motion_sensors_status import (
        AeDebtorIndicatorsDeviceInformationMotionSensorsStatus,
    )
    from .ae_debtor_indicators_device_information_screen_information import (
        AeDebtorIndicatorsDeviceInformationScreenInformation,
    )
    from .ae_debtor_indicators_device_information_screen_information_orientation import (
        AeDebtorIndicatorsDeviceInformationScreenInformationOrientation,
    )
    from .ae_debtor_indicators_device_information_touch_support import AeDebtorIndicatorsDeviceInformationTouchSupport
    from .ae_debtor_indicators_geo_location import AeDebtorIndicatorsGeoLocation
    from .ae_debtor_indicators_supplementary_data import AeDebtorIndicatorsSupplementaryData
    from .ae_debtor_indicators_user_behavior import AeDebtorIndicatorsUserBehavior
    from .ae_debtor_indicators_user_behavior_scroll_behavior import AeDebtorIndicatorsUserBehaviorScrollBehavior
    from .ae_debtor_indicators_user_behavior_scroll_behavior_direction import (
        AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection,
    )
    from .ae_debtor_indicators_user_name import AeDebtorIndicatorsUserName
    from .ae_event_notification import AeEventNotification
    from .ae_event_notification_webhook import AeEventNotificationWebhook
    from .ae_exchange_rate_information import AeExchangeRateInformation
    from .ae_exchange_rate_information_rate_type import AeExchangeRateInformationRateType
    from .ae_external_account_type_code import AeExternalAccountTypeCode
    from .ae_external_payment_charge_type_code import AeExternalPaymentChargeTypeCode
    from .ae_identification import AeIdentification
    from .ae_insurance_authorization_detail_properties import AeInsuranceAuthorizationDetailProperties
    from .ae_insurance_consent_body import AeInsuranceConsentBody
    from .ae_insurance_consent_body_data import AeInsuranceConsentBodyData
    from .ae_insurance_consent_body_meta import AeInsuranceConsentBodyMeta
    from .ae_insurance_consent_body_subscription import AeInsuranceConsentBodySubscription
    from .ae_insurance_consent_permission_codes import AeInsuranceConsentPermissionCodes
    from .ae_insurance_consent_permissions import AeInsuranceConsentPermissions
    from .ae_insurance_consent_permissions_insurance_type import AeInsuranceConsentPermissionsInsuranceType
    from .ae_insurance_consent_purpose import AeInsuranceConsentPurpose
    from .ae_insurance_open_finance_billing import AeInsuranceOpenFinanceBilling
    from .ae_insurance_open_finance_billing_post import AeInsuranceOpenFinanceBillingPost
    from .ae_insurance_open_finance_billing_post_purpose import AeInsuranceOpenFinanceBillingPostPurpose
    from .ae_insurance_open_finance_billing_purpose import AeInsuranceOpenFinanceBillingPurpose
    from .ae_is_creditor_pre_populated import AeIsCreditorPrePopulated
    from .ae_is_verifiedby_tpp import AeIsVerifiedbyTpp
    from .ae_meta_multi_authorization import AeMetaMultiAuthorization
    from .ae_meta_multi_authorization_authorizations_item import AeMetaMultiAuthorizationAuthorizationsItem
    from .ae_meta_multi_authorization_authorizations_item_authorization_status import (
        AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus,
    )
    from .ae_name import AeName
    from .ae_on_behalf_of import AeOnBehalfOf
    from .ae_on_behalf_of_identifier_type import AeOnBehalfOfIdentifierType
    from .ae_open_finance_billing import AeOpenFinanceBilling
    from .ae_payment_consent_response import AePaymentConsentResponse
    from .ae_payment_consent_response_data import AePaymentConsentResponseData
    from .ae_payment_consumption import AePaymentConsumption
    from .ae_payment_consumption_cumulative_value_of_payments import AePaymentConsumptionCumulativeValueOfPayments
    from .ae_payment_consumption_cumulative_value_of_payments_in_current_period import (
        AePaymentConsumptionCumulativeValueOfPaymentsInCurrentPeriod,
    )
    from .ae_payment_pii import AePaymentPii
    from .ae_payment_pii_initiation import AePaymentPiiInitiation
    from .ae_payment_pii_initiation_debtor_account import AePaymentPiiInitiationDebtorAccount
    from .ae_payment_pii_initiation_debtor_account_name import AePaymentPiiInitiationDebtorAccountName
    from .ae_payment_pii_initiation_debtor_account_scheme_name import AePaymentPiiInitiationDebtorAccountSchemeName
    from .ae_payment_purpose_code import AePaymentPurposeCode
    from .ae_period_start_date import AePeriodStartDate
    from .ae_period_type import AePeriodType
    from .ae_reference import AeReference
    from .ae_requested_execution_date import AeRequestedExecutionDate
    from .ae_revoked_by import AeRevokedBy
    from .ae_risk import AeRisk
    from .ae_risk_destination_delivery_address import AeRiskDestinationDeliveryAddress
    from .ae_risk_destination_delivery_address_recipient_name import AeRiskDestinationDeliveryAddressRecipientName
    from .ae_risk_destination_delivery_address_recipient_type import AeRiskDestinationDeliveryAddressRecipientType
    from .ae_risk_external_account_identification_code import AeRiskExternalAccountIdentificationCode
    from .ae_service_initiation_authorization_detail_properties import AeServiceInitiationAuthorizationDetailProperties
    from .ae_service_initiation_authorization_detail_properties_personal_identifiable_information import (
        AeServiceInitiationAuthorizationDetailPropertiesPersonalIdentifiableInformation,
    )
    from .ae_service_initiation_consent_control_parameters import AeServiceInitiationConsentControlParameters
    from .ae_service_initiation_consent_permission_codes import AeServiceInitiationConsentPermissionCodes
    from .ae_service_initiation_consent_schedule import AeServiceInitiationConsentSchedule
    from .ae_service_initiation_creditor_reference import AeServiceInitiationCreditorReference
    from .ae_service_initiation_debtor_reference import AeServiceInitiationDebtorReference
    from .ae_service_initiation_file_payment_consent import AeServiceInitiationFilePaymentConsent
    from .ae_service_initiation_fixed_defined_schedule import AeServiceInitiationFixedDefinedSchedule
    from .ae_service_initiation_fixed_on_demand import AeServiceInitiationFixedOnDemand
    from .ae_service_initiation_fixed_on_demand_controls import AeServiceInitiationFixedOnDemandControls
    from .ae_service_initiation_fixed_periodic_schedule import AeServiceInitiationFixedPeriodicSchedule
    from .ae_service_initiation_fixed_schedule import AeServiceInitiationFixedSchedule
    from .ae_service_initiation_future_dated_payment import AeServiceInitiationFutureDatedPayment
    from .ae_service_initiation_long_lived_payment_consent import AeServiceInitiationLongLivedPaymentConsent
    from .ae_service_initiation_long_lived_payment_consent_periodic_schedule import (
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedDefinedSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedOnDemand,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedPeriodicSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableDefinedSchedule,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableOnDemand,
        AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariablePeriodicSchedule,
    )
    from .ae_service_initiation_open_finance_billing import AeServiceInitiationOpenFinanceBilling
    from .ae_service_initiation_payment_purpose_code import AeServiceInitiationPaymentPurposeCode
    from .ae_service_initiation_reference import AeServiceInitiationReference
    from .ae_service_initiation_single_instant_payment import AeServiceInitiationSingleInstantPayment
    from .ae_service_initiation_single_payment import (
        AeServiceInitiationSinglePayment,
        AeServiceInitiationSinglePayment_SingleFutureDatedPayment,
        AeServiceInitiationSinglePayment_SingleInstantPayment,
    )
    from .ae_service_initiation_sponsored_tpp_information import AeServiceInitiationSponsoredTppInformation
    from .ae_service_initiation_variable_defined_schedule import AeServiceInitiationVariableDefinedSchedule
    from .ae_service_initiation_variable_on_demand import AeServiceInitiationVariableOnDemand
    from .ae_service_initiation_variable_on_demand_controls import AeServiceInitiationVariableOnDemandControls
    from .ae_service_initiation_variable_periodic_schedule import AeServiceInitiationVariablePeriodicSchedule
    from .ae_service_initiation_variable_schedule import AeServiceInitiationVariableSchedule
    from .ae_sponsored_tpp_information import AeSponsoredTppInformation
    from .ae_status_update_date_time import AeStatusUpdateDateTime
    from .ae_trading_name import AeTradingName
    from .ae_transaction_indicators import AeTransactionIndicators
    from .ae_transaction_indicators_channel import AeTransactionIndicatorsChannel
    from .ae_transaction_indicators_channel_type import AeTransactionIndicatorsChannelType
    from .ae_transaction_indicators_merchant_risk import AeTransactionIndicatorsMerchantRisk
    from .ae_transaction_indicators_merchant_risk_address_match_level import (
        AeTransactionIndicatorsMerchantRiskAddressMatchLevel,
    )
    from .ae_transaction_indicators_merchant_risk_delivery_timeframe import (
        AeTransactionIndicatorsMerchantRiskDeliveryTimeframe,
    )
    from .ae_transaction_indicators_merchant_risk_pre_order_purchase_indicator import (
        AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator,
    )
    from .ae_transaction_indicators_merchant_risk_reorder_items_indicator import (
        AeTransactionIndicatorsMerchantRiskReorderItemsIndicator,
    )
    from .ae_transaction_indicators_payment_process import AeTransactionIndicatorsPaymentProcess
    from .ae_transaction_indicators_sub_channel_type import AeTransactionIndicatorsSubChannelType
    from .ae_transaction_indicators_supplementary_data import AeTransactionIndicatorsSupplementaryData
    from .aejwe_payment_pii import AejwePaymentPii
    from .amount import Amount
    from .ar_consent_expiration_date_time import ArConsentExpirationDateTime
    from .augment_consent_response import AugmentConsentResponse
    from .authorization_details import (
        AuthorizationDetails,
        AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12,
        AuthorizationDetails_UrnOpenfinanceuaeInsuranceConsentV12,
        AuthorizationDetails_UrnOpenfinanceuaeServiceInitiationConsentV12,
    )
    from .authorization_details_data_sharing_consent import AuthorizationDetailsDataSharingConsent
    from .authorization_details_insurance_consent import AuthorizationDetailsInsuranceConsent
    from .cbuae_consent_body import CbuaeConsentBody
    from .consent import Consent
    from .consent_validate_response import ConsentValidateResponse
    from .consent_validate_response_data import ConsentValidateResponseData
    from .currency_code import CurrencyCode
    from .data_sharing_authorization_details import DataSharingAuthorizationDetails
    from .error import Error
    from .event_notification import EventNotification
    from .event_notification_webhook import EventNotificationWebhook
    from .insurance_authorization_details import InsuranceAuthorizationDetails
    from .is_single_authorization import IsSingleAuthorization
    from .meta import Meta
    from .new_consent import NewConsent
    from .new_consent_authorization_channel import NewConsentAuthorizationChannel
    from .oauth_scope import OauthScope
    from .on_behalf_of import OnBehalfOf
    from .on_behalf_of_identifier_type import OnBehalfOfIdentifierType
    from .patched_consent import PatchedConsent
    from .psu_identifiers import PsuIdentifiers
    from .service_initiation_authorization_details import ServiceInitiationAuthorizationDetails
    from .software_statement_properties import SoftwareStatementProperties
    from .tpp import Tpp
    from .validate_response_status_enum import ValidateResponseStatusEnum
    from .webhook import Webhook
_dynamic_imports: typing.Dict[str, str] = {
    "AeAcceptedAuthorizationType": ".ae_accepted_authorization_type",
    "AeAccountAccessAuthorizationDetailProperties": ".ae_account_access_authorization_detail_properties",
    "AeAccountAccessAuthorizationDetailsProperties": ".ae_account_access_authorization_details_properties",
    "AeAccountAccessConsentBody": ".ae_account_access_consent_body",
    "AeAccountAccessConsentBodyData": ".ae_account_access_consent_body_data",
    "AeAccountAccessConsentBodyMeta": ".ae_account_access_consent_body_meta",
    "AeAccountAccessConsentBodySubscription": ".ae_account_access_consent_body_subscription",
    "AeAccountAccessConsentPermissionCodes": ".ae_account_access_consent_permission_codes",
    "AeAccountAccessConsentPurpose": ".ae_account_access_consent_purpose",
    "AeAccountAccessConsentStatus": ".ae_account_access_consent_status",
    "AeAccountAccessOpenFinanceBilling": ".ae_account_access_open_finance_billing",
    "AeAccountAccessOpenFinanceBillingPost": ".ae_account_access_open_finance_billing_post",
    "AeAccountAccessOpenFinanceBillingPostPurpose": ".ae_account_access_open_finance_billing_post_purpose",
    "AeAccountAccessOpenFinanceBillingPostUserType": ".ae_account_access_open_finance_billing_post_user_type",
    "AeAccountAccessOpenFinanceBillingPurpose": ".ae_account_access_open_finance_billing_purpose",
    "AeAccountAccessOpenFinanceBillingUserType": ".ae_account_access_open_finance_billing_user_type",
    "AeAccountSubTypeCode": ".ae_account_sub_type_code",
    "AeAccountTypeCode": ".ae_account_type_code",
    "AeActiveCurrencyAmount": ".ae_active_currency_amount",
    "AeActiveOrHistoricAmount": ".ae_active_or_historic_amount",
    "AeActiveOrHistoricCurrencyCode": ".ae_active_or_historic_currency_code",
    "AeAdditionalAccountHolderIdentifiers": ".ae_additional_account_holder_identifiers",
    "AeAdditionalAccountHolderIdentifiersItem": ".ae_additional_account_holder_identifiers_item",
    "AeAddress": ".ae_address",
    "AeAddressItem": ".ae_address_item",
    "AeAddressItemAddressType": ".ae_address_item_address_type",
    "AeAddressItemCountrySubDivision": ".ae_address_item_country_sub_division",
    "AeAddressItemCountrySubDivisionZero": ".ae_address_item_country_sub_division_zero",
    "AeAmountAndCurrency": ".ae_amount_and_currency",
    "AeAuthorizationExpirationDateTime": ".ae_authorization_expiration_date_time",
    "AeBaseConsentId": ".ae_base_consent_id",
    "AeChargeBearerType1Code": ".ae_charge_bearer_type1code",
    "AeCharges": ".ae_charges",
    "AeChargesItem": ".ae_charges_item",
    "AeConfirmationOfPayeeResponse": ".ae_confirmation_of_payee_response",
    "AeConsentExpirationDateTime": ".ae_consent_expiration_date_time",
    "AeConsentId": ".ae_consent_id",
    "AeConsentPermissions": ".ae_consent_permissions",
    "AeConsentPermissionsItem": ".ae_consent_permissions_item",
    "AeConsentStatus": ".ae_consent_status",
    "AeCreationDateTime": ".ae_creation_date_time",
    "AeCreditor": ".ae_creditor",
    "AeCreditorCreditor": ".ae_creditor_creditor",
    "AeCreditorCreditorAccount": ".ae_creditor_creditor_account",
    "AeCreditorCreditorAccountType": ".ae_creditor_creditor_account_type",
    "AeCreditorCreditorAgent": ".ae_creditor_creditor_agent",
    "AeCreditorCreditorAgentSchemeName": ".ae_creditor_creditor_agent_scheme_name",
    "AeCreditorExternalAccountIdentificationCode": ".ae_creditor_external_account_identification_code",
    "AeCreditorIndicators": ".ae_creditor_indicators",
    "AeCreditorIndicatorsMerchantDetails": ".ae_creditor_indicators_merchant_details",
    "AeCreditorIndicatorsSupplementaryData": ".ae_creditor_indicators_supplementary_data",
    "AeCurrencyRequest": ".ae_currency_request",
    "AeCurrencyRequestExchangeRateInformation": ".ae_currency_request_exchange_rate_information",
    "AeCurrencyRequestExchangeRateInformationRateType": ".ae_currency_request_exchange_rate_information_rate_type",
    "AeCurrencyRequestInstructionPriority": ".ae_currency_request_instruction_priority",
    "AeDebtorIndicators": ".ae_debtor_indicators",
    "AeDebtorIndicatorsAccountRiskIndicators": ".ae_debtor_indicators_account_risk_indicators",
    "AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity": ".ae_debtor_indicators_account_risk_indicators_suspicious_activity",
    "AeDebtorIndicatorsAccountRiskIndicatorsTransactionHistory": ".ae_debtor_indicators_account_risk_indicators_transaction_history",
    "AeDebtorIndicatorsAppInformation": ".ae_debtor_indicators_app_information",
    "AeDebtorIndicatorsAuthentication": ".ae_debtor_indicators_authentication",
    "AeDebtorIndicatorsAuthenticationAuthenticationChannel": ".ae_debtor_indicators_authentication_authentication_channel",
    "AeDebtorIndicatorsAuthenticationAuthenticationFlow": ".ae_debtor_indicators_authentication_authentication_flow",
    "AeDebtorIndicatorsAuthenticationChallengeOutcome": ".ae_debtor_indicators_authentication_challenge_outcome",
    "AeDebtorIndicatorsAuthenticationInherenceFactor": ".ae_debtor_indicators_authentication_inherence_factor",
    "AeDebtorIndicatorsAuthenticationInherenceFactorType": ".ae_debtor_indicators_authentication_inherence_factor_type",
    "AeDebtorIndicatorsAuthenticationKnowledgeFactor": ".ae_debtor_indicators_authentication_knowledge_factor",
    "AeDebtorIndicatorsAuthenticationKnowledgeFactorType": ".ae_debtor_indicators_authentication_knowledge_factor_type",
    "AeDebtorIndicatorsAuthenticationPossessionFactor": ".ae_debtor_indicators_authentication_possession_factor",
    "AeDebtorIndicatorsAuthenticationPossessionFactorType": ".ae_debtor_indicators_authentication_possession_factor_type",
    "AeDebtorIndicatorsBiometricCapabilities": ".ae_debtor_indicators_biometric_capabilities",
    "AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem": ".ae_debtor_indicators_biometric_capabilities_biometric_types_item",
    "AeDebtorIndicatorsBrowserInformation": ".ae_debtor_indicators_browser_information",
    "AeDebtorIndicatorsDeviceInformation": ".ae_debtor_indicators_device_information",
    "AeDebtorIndicatorsDeviceInformationBatteryStatus": ".ae_debtor_indicators_device_information_battery_status",
    "AeDebtorIndicatorsDeviceInformationBindingStatus": ".ae_debtor_indicators_device_information_binding_status",
    "AeDebtorIndicatorsDeviceInformationConnectionType": ".ae_debtor_indicators_device_information_connection_type",
    "AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem": ".ae_debtor_indicators_device_information_device_environment_context_item",
    "AeDebtorIndicatorsDeviceInformationDeviceManufacturer": ".ae_debtor_indicators_device_information_device_manufacturer",
    "AeDebtorIndicatorsDeviceInformationDeviceType": ".ae_debtor_indicators_device_information_device_type",
    "AeDebtorIndicatorsDeviceInformationMotionSensors": ".ae_debtor_indicators_device_information_motion_sensors",
    "AeDebtorIndicatorsDeviceInformationMotionSensorsStatus": ".ae_debtor_indicators_device_information_motion_sensors_status",
    "AeDebtorIndicatorsDeviceInformationScreenInformation": ".ae_debtor_indicators_device_information_screen_information",
    "AeDebtorIndicatorsDeviceInformationScreenInformationOrientation": ".ae_debtor_indicators_device_information_screen_information_orientation",
    "AeDebtorIndicatorsDeviceInformationTouchSupport": ".ae_debtor_indicators_device_information_touch_support",
    "AeDebtorIndicatorsGeoLocation": ".ae_debtor_indicators_geo_location",
    "AeDebtorIndicatorsSupplementaryData": ".ae_debtor_indicators_supplementary_data",
    "AeDebtorIndicatorsUserBehavior": ".ae_debtor_indicators_user_behavior",
    "AeDebtorIndicatorsUserBehaviorScrollBehavior": ".ae_debtor_indicators_user_behavior_scroll_behavior",
    "AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection": ".ae_debtor_indicators_user_behavior_scroll_behavior_direction",
    "AeDebtorIndicatorsUserName": ".ae_debtor_indicators_user_name",
    "AeEventNotification": ".ae_event_notification",
    "AeEventNotificationWebhook": ".ae_event_notification_webhook",
    "AeExchangeRateInformation": ".ae_exchange_rate_information",
    "AeExchangeRateInformationRateType": ".ae_exchange_rate_information_rate_type",
    "AeExternalAccountTypeCode": ".ae_external_account_type_code",
    "AeExternalPaymentChargeTypeCode": ".ae_external_payment_charge_type_code",
    "AeIdentification": ".ae_identification",
    "AeInsuranceAuthorizationDetailProperties": ".ae_insurance_authorization_detail_properties",
    "AeInsuranceConsentBody": ".ae_insurance_consent_body",
    "AeInsuranceConsentBodyData": ".ae_insurance_consent_body_data",
    "AeInsuranceConsentBodyMeta": ".ae_insurance_consent_body_meta",
    "AeInsuranceConsentBodySubscription": ".ae_insurance_consent_body_subscription",
    "AeInsuranceConsentPermissionCodes": ".ae_insurance_consent_permission_codes",
    "AeInsuranceConsentPermissions": ".ae_insurance_consent_permissions",
    "AeInsuranceConsentPermissionsInsuranceType": ".ae_insurance_consent_permissions_insurance_type",
    "AeInsuranceConsentPurpose": ".ae_insurance_consent_purpose",
    "AeInsuranceOpenFinanceBilling": ".ae_insurance_open_finance_billing",
    "AeInsuranceOpenFinanceBillingPost": ".ae_insurance_open_finance_billing_post",
    "AeInsuranceOpenFinanceBillingPostPurpose": ".ae_insurance_open_finance_billing_post_purpose",
    "AeInsuranceOpenFinanceBillingPurpose": ".ae_insurance_open_finance_billing_purpose",
    "AeIsCreditorPrePopulated": ".ae_is_creditor_pre_populated",
    "AeIsVerifiedbyTpp": ".ae_is_verifiedby_tpp",
    "AeMetaMultiAuthorization": ".ae_meta_multi_authorization",
    "AeMetaMultiAuthorizationAuthorizationsItem": ".ae_meta_multi_authorization_authorizations_item",
    "AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus": ".ae_meta_multi_authorization_authorizations_item_authorization_status",
    "AeName": ".ae_name",
    "AeOnBehalfOf": ".ae_on_behalf_of",
    "AeOnBehalfOfIdentifierType": ".ae_on_behalf_of_identifier_type",
    "AeOpenFinanceBilling": ".ae_open_finance_billing",
    "AePaymentConsentResponse": ".ae_payment_consent_response",
    "AePaymentConsentResponseData": ".ae_payment_consent_response_data",
    "AePaymentConsumption": ".ae_payment_consumption",
    "AePaymentConsumptionCumulativeValueOfPayments": ".ae_payment_consumption_cumulative_value_of_payments",
    "AePaymentConsumptionCumulativeValueOfPaymentsInCurrentPeriod": ".ae_payment_consumption_cumulative_value_of_payments_in_current_period",
    "AePaymentPii": ".ae_payment_pii",
    "AePaymentPiiInitiation": ".ae_payment_pii_initiation",
    "AePaymentPiiInitiationDebtorAccount": ".ae_payment_pii_initiation_debtor_account",
    "AePaymentPiiInitiationDebtorAccountName": ".ae_payment_pii_initiation_debtor_account_name",
    "AePaymentPiiInitiationDebtorAccountSchemeName": ".ae_payment_pii_initiation_debtor_account_scheme_name",
    "AePaymentPurposeCode": ".ae_payment_purpose_code",
    "AePeriodStartDate": ".ae_period_start_date",
    "AePeriodType": ".ae_period_type",
    "AeReference": ".ae_reference",
    "AeRequestedExecutionDate": ".ae_requested_execution_date",
    "AeRevokedBy": ".ae_revoked_by",
    "AeRisk": ".ae_risk",
    "AeRiskDestinationDeliveryAddress": ".ae_risk_destination_delivery_address",
    "AeRiskDestinationDeliveryAddressRecipientName": ".ae_risk_destination_delivery_address_recipient_name",
    "AeRiskDestinationDeliveryAddressRecipientType": ".ae_risk_destination_delivery_address_recipient_type",
    "AeRiskExternalAccountIdentificationCode": ".ae_risk_external_account_identification_code",
    "AeServiceInitiationAuthorizationDetailProperties": ".ae_service_initiation_authorization_detail_properties",
    "AeServiceInitiationAuthorizationDetailPropertiesPersonalIdentifiableInformation": ".ae_service_initiation_authorization_detail_properties_personal_identifiable_information",
    "AeServiceInitiationConsentControlParameters": ".ae_service_initiation_consent_control_parameters",
    "AeServiceInitiationConsentPermissionCodes": ".ae_service_initiation_consent_permission_codes",
    "AeServiceInitiationConsentSchedule": ".ae_service_initiation_consent_schedule",
    "AeServiceInitiationCreditorReference": ".ae_service_initiation_creditor_reference",
    "AeServiceInitiationDebtorReference": ".ae_service_initiation_debtor_reference",
    "AeServiceInitiationFilePaymentConsent": ".ae_service_initiation_file_payment_consent",
    "AeServiceInitiationFixedDefinedSchedule": ".ae_service_initiation_fixed_defined_schedule",
    "AeServiceInitiationFixedOnDemand": ".ae_service_initiation_fixed_on_demand",
    "AeServiceInitiationFixedOnDemandControls": ".ae_service_initiation_fixed_on_demand_controls",
    "AeServiceInitiationFixedPeriodicSchedule": ".ae_service_initiation_fixed_periodic_schedule",
    "AeServiceInitiationFixedSchedule": ".ae_service_initiation_fixed_schedule",
    "AeServiceInitiationFutureDatedPayment": ".ae_service_initiation_future_dated_payment",
    "AeServiceInitiationLongLivedPaymentConsent": ".ae_service_initiation_long_lived_payment_consent",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule": ".ae_service_initiation_long_lived_payment_consent_periodic_schedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedDefinedSchedule": ".ae_service_initiation_long_lived_payment_consent_periodic_schedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedOnDemand": ".ae_service_initiation_long_lived_payment_consent_periodic_schedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedPeriodicSchedule": ".ae_service_initiation_long_lived_payment_consent_periodic_schedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableDefinedSchedule": ".ae_service_initiation_long_lived_payment_consent_periodic_schedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableOnDemand": ".ae_service_initiation_long_lived_payment_consent_periodic_schedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariablePeriodicSchedule": ".ae_service_initiation_long_lived_payment_consent_periodic_schedule",
    "AeServiceInitiationOpenFinanceBilling": ".ae_service_initiation_open_finance_billing",
    "AeServiceInitiationPaymentPurposeCode": ".ae_service_initiation_payment_purpose_code",
    "AeServiceInitiationReference": ".ae_service_initiation_reference",
    "AeServiceInitiationSingleInstantPayment": ".ae_service_initiation_single_instant_payment",
    "AeServiceInitiationSinglePayment": ".ae_service_initiation_single_payment",
    "AeServiceInitiationSinglePayment_SingleFutureDatedPayment": ".ae_service_initiation_single_payment",
    "AeServiceInitiationSinglePayment_SingleInstantPayment": ".ae_service_initiation_single_payment",
    "AeServiceInitiationSponsoredTppInformation": ".ae_service_initiation_sponsored_tpp_information",
    "AeServiceInitiationVariableDefinedSchedule": ".ae_service_initiation_variable_defined_schedule",
    "AeServiceInitiationVariableOnDemand": ".ae_service_initiation_variable_on_demand",
    "AeServiceInitiationVariableOnDemandControls": ".ae_service_initiation_variable_on_demand_controls",
    "AeServiceInitiationVariablePeriodicSchedule": ".ae_service_initiation_variable_periodic_schedule",
    "AeServiceInitiationVariableSchedule": ".ae_service_initiation_variable_schedule",
    "AeSponsoredTppInformation": ".ae_sponsored_tpp_information",
    "AeStatusUpdateDateTime": ".ae_status_update_date_time",
    "AeTradingName": ".ae_trading_name",
    "AeTransactionIndicators": ".ae_transaction_indicators",
    "AeTransactionIndicatorsChannel": ".ae_transaction_indicators_channel",
    "AeTransactionIndicatorsChannelType": ".ae_transaction_indicators_channel_type",
    "AeTransactionIndicatorsMerchantRisk": ".ae_transaction_indicators_merchant_risk",
    "AeTransactionIndicatorsMerchantRiskAddressMatchLevel": ".ae_transaction_indicators_merchant_risk_address_match_level",
    "AeTransactionIndicatorsMerchantRiskDeliveryTimeframe": ".ae_transaction_indicators_merchant_risk_delivery_timeframe",
    "AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator": ".ae_transaction_indicators_merchant_risk_pre_order_purchase_indicator",
    "AeTransactionIndicatorsMerchantRiskReorderItemsIndicator": ".ae_transaction_indicators_merchant_risk_reorder_items_indicator",
    "AeTransactionIndicatorsPaymentProcess": ".ae_transaction_indicators_payment_process",
    "AeTransactionIndicatorsSubChannelType": ".ae_transaction_indicators_sub_channel_type",
    "AeTransactionIndicatorsSupplementaryData": ".ae_transaction_indicators_supplementary_data",
    "AejwePaymentPii": ".aejwe_payment_pii",
    "Amount": ".amount",
    "ArConsentExpirationDateTime": ".ar_consent_expiration_date_time",
    "AugmentConsentResponse": ".augment_consent_response",
    "AuthorizationDetails": ".authorization_details",
    "AuthorizationDetailsDataSharingConsent": ".authorization_details_data_sharing_consent",
    "AuthorizationDetailsInsuranceConsent": ".authorization_details_insurance_consent",
    "AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12": ".authorization_details",
    "AuthorizationDetails_UrnOpenfinanceuaeInsuranceConsentV12": ".authorization_details",
    "AuthorizationDetails_UrnOpenfinanceuaeServiceInitiationConsentV12": ".authorization_details",
    "CbuaeConsentBody": ".cbuae_consent_body",
    "Consent": ".consent",
    "ConsentValidateResponse": ".consent_validate_response",
    "ConsentValidateResponseData": ".consent_validate_response_data",
    "CurrencyCode": ".currency_code",
    "DataSharingAuthorizationDetails": ".data_sharing_authorization_details",
    "Error": ".error",
    "EventNotification": ".event_notification",
    "EventNotificationWebhook": ".event_notification_webhook",
    "InsuranceAuthorizationDetails": ".insurance_authorization_details",
    "IsSingleAuthorization": ".is_single_authorization",
    "Meta": ".meta",
    "NewConsent": ".new_consent",
    "NewConsentAuthorizationChannel": ".new_consent_authorization_channel",
    "OauthScope": ".oauth_scope",
    "OnBehalfOf": ".on_behalf_of",
    "OnBehalfOfIdentifierType": ".on_behalf_of_identifier_type",
    "PatchedConsent": ".patched_consent",
    "PsuIdentifiers": ".psu_identifiers",
    "ServiceInitiationAuthorizationDetails": ".service_initiation_authorization_details",
    "SoftwareStatementProperties": ".software_statement_properties",
    "Tpp": ".tpp",
    "ValidateResponseStatusEnum": ".validate_response_status_enum",
    "Webhook": ".webhook",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "AeAcceptedAuthorizationType",
    "AeAccountAccessAuthorizationDetailProperties",
    "AeAccountAccessAuthorizationDetailsProperties",
    "AeAccountAccessConsentBody",
    "AeAccountAccessConsentBodyData",
    "AeAccountAccessConsentBodyMeta",
    "AeAccountAccessConsentBodySubscription",
    "AeAccountAccessConsentPermissionCodes",
    "AeAccountAccessConsentPurpose",
    "AeAccountAccessConsentStatus",
    "AeAccountAccessOpenFinanceBilling",
    "AeAccountAccessOpenFinanceBillingPost",
    "AeAccountAccessOpenFinanceBillingPostPurpose",
    "AeAccountAccessOpenFinanceBillingPostUserType",
    "AeAccountAccessOpenFinanceBillingPurpose",
    "AeAccountAccessOpenFinanceBillingUserType",
    "AeAccountSubTypeCode",
    "AeAccountTypeCode",
    "AeActiveCurrencyAmount",
    "AeActiveOrHistoricAmount",
    "AeActiveOrHistoricCurrencyCode",
    "AeAdditionalAccountHolderIdentifiers",
    "AeAdditionalAccountHolderIdentifiersItem",
    "AeAddress",
    "AeAddressItem",
    "AeAddressItemAddressType",
    "AeAddressItemCountrySubDivision",
    "AeAddressItemCountrySubDivisionZero",
    "AeAmountAndCurrency",
    "AeAuthorizationExpirationDateTime",
    "AeBaseConsentId",
    "AeChargeBearerType1Code",
    "AeCharges",
    "AeChargesItem",
    "AeConfirmationOfPayeeResponse",
    "AeConsentExpirationDateTime",
    "AeConsentId",
    "AeConsentPermissions",
    "AeConsentPermissionsItem",
    "AeConsentStatus",
    "AeCreationDateTime",
    "AeCreditor",
    "AeCreditorCreditor",
    "AeCreditorCreditorAccount",
    "AeCreditorCreditorAccountType",
    "AeCreditorCreditorAgent",
    "AeCreditorCreditorAgentSchemeName",
    "AeCreditorExternalAccountIdentificationCode",
    "AeCreditorIndicators",
    "AeCreditorIndicatorsMerchantDetails",
    "AeCreditorIndicatorsSupplementaryData",
    "AeCurrencyRequest",
    "AeCurrencyRequestExchangeRateInformation",
    "AeCurrencyRequestExchangeRateInformationRateType",
    "AeCurrencyRequestInstructionPriority",
    "AeDebtorIndicators",
    "AeDebtorIndicatorsAccountRiskIndicators",
    "AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity",
    "AeDebtorIndicatorsAccountRiskIndicatorsTransactionHistory",
    "AeDebtorIndicatorsAppInformation",
    "AeDebtorIndicatorsAuthentication",
    "AeDebtorIndicatorsAuthenticationAuthenticationChannel",
    "AeDebtorIndicatorsAuthenticationAuthenticationFlow",
    "AeDebtorIndicatorsAuthenticationChallengeOutcome",
    "AeDebtorIndicatorsAuthenticationInherenceFactor",
    "AeDebtorIndicatorsAuthenticationInherenceFactorType",
    "AeDebtorIndicatorsAuthenticationKnowledgeFactor",
    "AeDebtorIndicatorsAuthenticationKnowledgeFactorType",
    "AeDebtorIndicatorsAuthenticationPossessionFactor",
    "AeDebtorIndicatorsAuthenticationPossessionFactorType",
    "AeDebtorIndicatorsBiometricCapabilities",
    "AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem",
    "AeDebtorIndicatorsBrowserInformation",
    "AeDebtorIndicatorsDeviceInformation",
    "AeDebtorIndicatorsDeviceInformationBatteryStatus",
    "AeDebtorIndicatorsDeviceInformationBindingStatus",
    "AeDebtorIndicatorsDeviceInformationConnectionType",
    "AeDebtorIndicatorsDeviceInformationDeviceEnvironmentContextItem",
    "AeDebtorIndicatorsDeviceInformationDeviceManufacturer",
    "AeDebtorIndicatorsDeviceInformationDeviceType",
    "AeDebtorIndicatorsDeviceInformationMotionSensors",
    "AeDebtorIndicatorsDeviceInformationMotionSensorsStatus",
    "AeDebtorIndicatorsDeviceInformationScreenInformation",
    "AeDebtorIndicatorsDeviceInformationScreenInformationOrientation",
    "AeDebtorIndicatorsDeviceInformationTouchSupport",
    "AeDebtorIndicatorsGeoLocation",
    "AeDebtorIndicatorsSupplementaryData",
    "AeDebtorIndicatorsUserBehavior",
    "AeDebtorIndicatorsUserBehaviorScrollBehavior",
    "AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection",
    "AeDebtorIndicatorsUserName",
    "AeEventNotification",
    "AeEventNotificationWebhook",
    "AeExchangeRateInformation",
    "AeExchangeRateInformationRateType",
    "AeExternalAccountTypeCode",
    "AeExternalPaymentChargeTypeCode",
    "AeIdentification",
    "AeInsuranceAuthorizationDetailProperties",
    "AeInsuranceConsentBody",
    "AeInsuranceConsentBodyData",
    "AeInsuranceConsentBodyMeta",
    "AeInsuranceConsentBodySubscription",
    "AeInsuranceConsentPermissionCodes",
    "AeInsuranceConsentPermissions",
    "AeInsuranceConsentPermissionsInsuranceType",
    "AeInsuranceConsentPurpose",
    "AeInsuranceOpenFinanceBilling",
    "AeInsuranceOpenFinanceBillingPost",
    "AeInsuranceOpenFinanceBillingPostPurpose",
    "AeInsuranceOpenFinanceBillingPurpose",
    "AeIsCreditorPrePopulated",
    "AeIsVerifiedbyTpp",
    "AeMetaMultiAuthorization",
    "AeMetaMultiAuthorizationAuthorizationsItem",
    "AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus",
    "AeName",
    "AeOnBehalfOf",
    "AeOnBehalfOfIdentifierType",
    "AeOpenFinanceBilling",
    "AePaymentConsentResponse",
    "AePaymentConsentResponseData",
    "AePaymentConsumption",
    "AePaymentConsumptionCumulativeValueOfPayments",
    "AePaymentConsumptionCumulativeValueOfPaymentsInCurrentPeriod",
    "AePaymentPii",
    "AePaymentPiiInitiation",
    "AePaymentPiiInitiationDebtorAccount",
    "AePaymentPiiInitiationDebtorAccountName",
    "AePaymentPiiInitiationDebtorAccountSchemeName",
    "AePaymentPurposeCode",
    "AePeriodStartDate",
    "AePeriodType",
    "AeReference",
    "AeRequestedExecutionDate",
    "AeRevokedBy",
    "AeRisk",
    "AeRiskDestinationDeliveryAddress",
    "AeRiskDestinationDeliveryAddressRecipientName",
    "AeRiskDestinationDeliveryAddressRecipientType",
    "AeRiskExternalAccountIdentificationCode",
    "AeServiceInitiationAuthorizationDetailProperties",
    "AeServiceInitiationAuthorizationDetailPropertiesPersonalIdentifiableInformation",
    "AeServiceInitiationConsentControlParameters",
    "AeServiceInitiationConsentPermissionCodes",
    "AeServiceInitiationConsentSchedule",
    "AeServiceInitiationCreditorReference",
    "AeServiceInitiationDebtorReference",
    "AeServiceInitiationFilePaymentConsent",
    "AeServiceInitiationFixedDefinedSchedule",
    "AeServiceInitiationFixedOnDemand",
    "AeServiceInitiationFixedOnDemandControls",
    "AeServiceInitiationFixedPeriodicSchedule",
    "AeServiceInitiationFixedSchedule",
    "AeServiceInitiationFutureDatedPayment",
    "AeServiceInitiationLongLivedPaymentConsent",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedDefinedSchedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedOnDemand",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_FixedPeriodicSchedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableDefinedSchedule",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariableOnDemand",
    "AeServiceInitiationLongLivedPaymentConsentPeriodicSchedule_VariablePeriodicSchedule",
    "AeServiceInitiationOpenFinanceBilling",
    "AeServiceInitiationPaymentPurposeCode",
    "AeServiceInitiationReference",
    "AeServiceInitiationSingleInstantPayment",
    "AeServiceInitiationSinglePayment",
    "AeServiceInitiationSinglePayment_SingleFutureDatedPayment",
    "AeServiceInitiationSinglePayment_SingleInstantPayment",
    "AeServiceInitiationSponsoredTppInformation",
    "AeServiceInitiationVariableDefinedSchedule",
    "AeServiceInitiationVariableOnDemand",
    "AeServiceInitiationVariableOnDemandControls",
    "AeServiceInitiationVariablePeriodicSchedule",
    "AeServiceInitiationVariableSchedule",
    "AeSponsoredTppInformation",
    "AeStatusUpdateDateTime",
    "AeTradingName",
    "AeTransactionIndicators",
    "AeTransactionIndicatorsChannel",
    "AeTransactionIndicatorsChannelType",
    "AeTransactionIndicatorsMerchantRisk",
    "AeTransactionIndicatorsMerchantRiskAddressMatchLevel",
    "AeTransactionIndicatorsMerchantRiskDeliveryTimeframe",
    "AeTransactionIndicatorsMerchantRiskPreOrderPurchaseIndicator",
    "AeTransactionIndicatorsMerchantRiskReorderItemsIndicator",
    "AeTransactionIndicatorsPaymentProcess",
    "AeTransactionIndicatorsSubChannelType",
    "AeTransactionIndicatorsSupplementaryData",
    "AejwePaymentPii",
    "Amount",
    "ArConsentExpirationDateTime",
    "AugmentConsentResponse",
    "AuthorizationDetails",
    "AuthorizationDetailsDataSharingConsent",
    "AuthorizationDetailsInsuranceConsent",
    "AuthorizationDetails_UrnOpenfinanceuaeAccountAccessConsentV12",
    "AuthorizationDetails_UrnOpenfinanceuaeInsuranceConsentV12",
    "AuthorizationDetails_UrnOpenfinanceuaeServiceInitiationConsentV12",
    "CbuaeConsentBody",
    "Consent",
    "ConsentValidateResponse",
    "ConsentValidateResponseData",
    "CurrencyCode",
    "DataSharingAuthorizationDetails",
    "Error",
    "EventNotification",
    "EventNotificationWebhook",
    "InsuranceAuthorizationDetails",
    "IsSingleAuthorization",
    "Meta",
    "NewConsent",
    "NewConsentAuthorizationChannel",
    "OauthScope",
    "OnBehalfOf",
    "OnBehalfOfIdentifierType",
    "PatchedConsent",
    "PsuIdentifiers",
    "ServiceInitiationAuthorizationDetails",
    "SoftwareStatementProperties",
    "Tpp",
    "ValidateResponseStatusEnum",
    "Webhook",
]
