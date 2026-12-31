



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account_id import AccountId
    from .activity_timestamps import ActivityTimestamps
    from .authcapturecurrencymismatch import Authcapturecurrencymismatch
    from .authcapturecurrencymismatch_description import AuthcapturecurrencymismatchDescription
    from .authcapturecurrencymismatch_issue import AuthcapturecurrencymismatchIssue
    from .authcurrencymismatch import Authcurrencymismatch
    from .authcurrencymismatch_description import AuthcurrencymismatchDescription
    from .authorization import Authorization
    from .authorization2 import Authorization2
    from .authorization2all_of2 import Authorization2AllOf2
    from .authorization_all_of2 import AuthorizationAllOf2
    from .authorization_status import AuthorizationStatus
    from .authorization_status_details import AuthorizationStatusDetails
    from .authorization_status_details_reason import AuthorizationStatusDetailsReason
    from .authorization_status_status import AuthorizationStatusStatus
    from .authorizationalreadycaptured import Authorizationalreadycaptured
    from .authorizationalreadycaptured1 import Authorizationalreadycaptured1
    from .authorizationalreadycaptured1description import Authorizationalreadycaptured1Description
    from .authorizationalreadycaptured_description import AuthorizationalreadycapturedDescription
    from .authorizationalreadycaptured_issue import AuthorizationalreadycapturedIssue
    from .authorizationdenied import Authorizationdenied
    from .authorizationdenied_description import AuthorizationdeniedDescription
    from .authorizationdenied_issue import AuthorizationdeniedIssue
    from .authorizationexpired import Authorizationexpired
    from .authorizationexpired_description import AuthorizationexpiredDescription
    from .authorizationexpired_issue import AuthorizationexpiredIssue
    from .authorizations_reauthorize400 import AuthorizationsReauthorize400
    from .authorizations_reauthorize422 import AuthorizationsReauthorize422
    from .authorizations_void422 import AuthorizationsVoid422
    from .authorizationsreauthorize400details import (
        Authorizationsreauthorize400Details,
        Authorizationsreauthorize400Details_InvalidParameterSyntax,
        Authorizationsreauthorize400Details_InvalidStringLength,
        Authorizationsreauthorize400Details_InvalidStringMaxLength,
        Authorizationsreauthorize400Details_MissingRequiredParameter,
    )
    from .authorizationsreauthorize422details import (
        Authorizationsreauthorize422Details,
        Authorizationsreauthorize422Details_AuthCurrencyMismatch,
        Authorizationsreauthorize422Details_AuthorizationAlreadyCaptured,
        Authorizationsreauthorize422Details_AuthorizationVoided,
        Authorizationsreauthorize422Details_CannotBeZeroOrNegative,
        Authorizationsreauthorize422Details_DecimalPrecision,
        Authorizationsreauthorize422Details_DecimalsNotSupported,
        Authorizationsreauthorize422Details_InvalidCurrencyCode,
        Authorizationsreauthorize422Details_PayeeAccountLockedOrClosed,
        Authorizationsreauthorize422Details_PayeeAccountRestricted,
        Authorizationsreauthorize422Details_PayerAccountLockedOrClosed,
        Authorizationsreauthorize422Details_PayerCannotPay,
        Authorizationsreauthorize422Details_ReauthorizationNotSupported,
        Authorizationsreauthorize422Details_TransactionRefused,
    )
    from .authorizationsvoid422details import (
        Authorizationsvoid422Details,
        Authorizationsvoid422Details_CannotBeVoided,
        Authorizationsvoid422Details_PreviouslyCaptured,
        Authorizationsvoid422Details_PreviouslyVoided,
    )
    from .authorizationvoided import Authorizationvoided
    from .authorizationvoided1 import Authorizationvoided1
    from .authorizationvoided1description import Authorizationvoided1Description
    from .authorizationvoided_description import AuthorizationvoidedDescription
    from .authorizationvoided_issue import AuthorizationvoidedIssue
    from .cannotbenegative import Cannotbenegative
    from .cannotbevoided import Cannotbevoided
    from .cannotbevoided_description import CannotbevoidedDescription
    from .cannotbezeroornegative import Cannotbezeroornegative
    from .cannotbezeroornegative1 import Cannotbezeroornegative1
    from .cannotbezeroornegative1description import Cannotbezeroornegative1Description
    from .cannotbezeroornegative2 import Cannotbezeroornegative2
    from .cannotbezeroornegative_description import CannotbezeroornegativeDescription
    from .cannotbezeroornegative_issue import CannotbezeroornegativeIssue
    from .capture import Capture
    from .capture2 import Capture2
    from .capture2all_of2 import Capture2AllOf2
    from .capture_all_of2 import CaptureAllOf2
    from .capture_request_all_of2 import CaptureRequestAllOf2
    from .capture_status import CaptureStatus
    from .capture_status_details import CaptureStatusDetails
    from .capture_status_details_reason import CaptureStatusDetailsReason
    from .capture_status_status import CaptureStatusStatus
    from .capturefullyrefunded import Capturefullyrefunded
    from .capturefullyrefunded_description import CapturefullyrefundedDescription
    from .captures_refund400 import CapturesRefund400
    from .captures_refund422 import CapturesRefund422
    from .capturesrefund400details import (
        Capturesrefund400Details,
        Capturesrefund400Details_InvalidParameterSyntax,
        Capturesrefund400Details_InvalidStringLength,
        Capturesrefund400Details_MissingRequiredParameter,
    )
    from .capturesrefund422details import (
        Capturesrefund422Details,
        Capturesrefund422Details_CannotBeNegative,
        Capturesrefund422Details_CannotBeZeroOrNegative,
        Capturesrefund422Details_CaptureFullyRefunded,
        Capturesrefund422Details_CurrencyMismatch,
        Capturesrefund422Details_DecimalPrecision,
        Capturesrefund422Details_DecimalsNotSupported,
        Capturesrefund422Details_DuplicateInvoiceId,
        Capturesrefund422Details_InvalidCurrencyCode,
        Capturesrefund422Details_MaxNumberOfRefundsExceeded,
        Capturesrefund422Details_PartialRefundNotAllowed,
        Capturesrefund422Details_PayeeAccountLockedOrClosed,
        Capturesrefund422Details_PayeeAccountRestricted,
        Capturesrefund422Details_PayerAccountLockedOrClosed,
        Capturesrefund422Details_PendingCapture,
        Capturesrefund422Details_PlatformFeeExceeded,
        Capturesrefund422Details_PlatformFeeNotEnabled,
        Capturesrefund422Details_RefundAmountExceeded,
        Capturesrefund422Details_RefundAmountTooLow,
        Capturesrefund422Details_RefundCaptureCurrencyMismatch,
        Capturesrefund422Details_RefundFailedInsufficientFunds,
        Capturesrefund422Details_RefundIsRestricted,
        Capturesrefund422Details_RefundNotAllowed,
        Capturesrefund422Details_RefundNotPermittedDueToChargeback,
        Capturesrefund422Details_RefundTimeLimitExceeded,
        Capturesrefund422Details_TransactionDisputed,
    )
    from .card_brand import CardBrand
    from .currency_code import CurrencyCode
    from .currencymismatch import Currencymismatch
    from .date_time import DateTime
    from .decimalprecision import Decimalprecision
    from .decimalprecision1 import Decimalprecision1
    from .decimalprecision1description import Decimalprecision1Description
    from .decimalprecision2 import Decimalprecision2
    from .decimalprecision_description import DecimalprecisionDescription
    from .decimalprecision_issue import DecimalprecisionIssue
    from .decimalsnotsupported import Decimalsnotsupported
    from .decimalsnotsupported1 import Decimalsnotsupported1
    from .decimalsnotsupported1description import Decimalsnotsupported1Description
    from .decimalsnotsupported2 import Decimalsnotsupported2
    from .decimalsnotsupported_description import DecimalsnotsupportedDescription
    from .decimalsnotsupported_issue import DecimalsnotsupportedIssue
    from .disbursement_mode import DisbursementMode
    from .duplicateinvoiceid import Duplicateinvoiceid
    from .duplicateinvoiceid1 import Duplicateinvoiceid1
    from .duplicateinvoiceid1description import Duplicateinvoiceid1Description
    from .duplicateinvoiceid_description import DuplicateinvoiceidDescription
    from .duplicateinvoiceid_issue import DuplicateinvoiceidIssue
    from .email import Email
    from .error400 import Error400
    from .error400message import Error400Message
    from .error400name import Error400Name
    from .error401 import Error401
    from .error401message import Error401Message
    from .error401name import Error401Name
    from .error403 import Error403
    from .error403message import Error403Message
    from .error403name import Error403Name
    from .error404 import Error404
    from .error404message import Error404Message
    from .error404name import Error404Name
    from .error409 import Error409
    from .error409message import Error409Message
    from .error409name import Error409Name
    from .error415 import Error415
    from .error415message import Error415Message
    from .error422 import Error422
    from .error422message import Error422Message
    from .error422name import Error422Name
    from .error500 import Error500
    from .error500message import Error500Message
    from .error503 import Error503
    from .error503message import Error503Message
    from .error_default import (
        ErrorDefault,
        ErrorDefault_AuthenticationFailure,
        ErrorDefault_InternalServerError,
        ErrorDefault_InvalidRequest,
        ErrorDefault_NotAuthorized,
        ErrorDefault_ResourceConflict,
        ErrorDefault_ResourceNotFound,
        ErrorDefault_ServiceUnavailable,
        ErrorDefault_UnprocessableEntity,
        ErrorDefault_UnsupportedMediaType,
    )
    from .error_details import ErrorDetails
    from .error_link_description import ErrorLinkDescription
    from .error_link_description_method import ErrorLinkDescriptionMethod
    from .error_location import ErrorLocation
    from .exchange_rate import ExchangeRate
    from .four_hundred import FourHundred
    from .four_hundred_details import (
        FourHundredDetails,
        FourHundredDetails_InvalidParameterSyntax,
        FourHundredDetails_InvalidParameterValue,
        FourHundredDetails_InvalidStringLength,
        FourHundredDetails_InvalidStringMaxLength,
        FourHundredDetails_MissingRequiredParameter,
    )
    from .four_hundred_four import FourHundredFour
    from .four_hundred_four_details import FourHundredFourDetails
    from .four_hundred_nine import FourHundredNine
    from .four_hundred_nine_details import FourHundredNineDetails
    from .four_hundred_one import FourHundredOne
    from .four_hundred_one_details import FourHundredOneDetails
    from .four_hundred_three import FourHundredThree
    from .four_hundred_three_details import FourHundredThreeDetails
    from .four_hundred_twenty_two import FourHundredTwentyTwo
    from .four_hundred_twenty_two_details import FourHundredTwentyTwoDetails
    from .inline_response400 import InlineResponse400
    from .inline_response4001 import InlineResponse4001
    from .inline_response4002 import InlineResponse4002
    from .inline_response401 import InlineResponse401
    from .inline_response403 import InlineResponse403
    from .inline_response404 import InlineResponse404
    from .inline_response409 import InlineResponse409
    from .inline_response422 import InlineResponse422
    from .inline_response4221 import InlineResponse4221
    from .inline_response4222 import InlineResponse4222
    from .inline_response4223 import InlineResponse4223
    from .invalidaccountstatus import Invalidaccountstatus
    from .invalidaccountstatus_description import InvalidaccountstatusDescription
    from .invalidaccountstatus_issue import InvalidaccountstatusIssue
    from .invalidcurrencycode import Invalidcurrencycode
    from .invalidcurrencycode1 import Invalidcurrencycode1
    from .invalidcurrencycode1description import Invalidcurrencycode1Description
    from .invalidcurrencycode2 import Invalidcurrencycode2
    from .invalidcurrencycode_description import InvalidcurrencycodeDescription
    from .invalidcurrencycode_issue import InvalidcurrencycodeIssue
    from .invalidparametersyntax import Invalidparametersyntax
    from .invalidparametersyntax1 import Invalidparametersyntax1
    from .invalidparametersyntax1description import Invalidparametersyntax1Description
    from .invalidparametersyntax2 import Invalidparametersyntax2
    from .invalidparametersyntax_description import InvalidparametersyntaxDescription
    from .invalidparametervalue import Invalidparametervalue
    from .invalidparametervalue_description import InvalidparametervalueDescription
    from .invalidresourceid import Invalidresourceid
    from .invalidresourceid_description import InvalidresourceidDescription
    from .invalidresourceid_issue import InvalidresourceidIssue
    from .invalidstringlength import Invalidstringlength
    from .invalidstringlength1 import Invalidstringlength1
    from .invalidstringlength1description import Invalidstringlength1Description
    from .invalidstringlength2 import Invalidstringlength2
    from .invalidstringlength_description import InvalidstringlengthDescription
    from .invalidstringmaxlength import Invalidstringmaxlength
    from .invalidstringmaxlength1 import Invalidstringmaxlength1
    from .invalidstringmaxlength1description import Invalidstringmaxlength1Description
    from .invalidstringmaxlength_description import InvalidstringmaxlengthDescription
    from .link_description import LinkDescription
    from .link_description_method import LinkDescriptionMethod
    from .maxcaptureamountexceeded import Maxcaptureamountexceeded
    from .maxcaptureamountexceeded_description import MaxcaptureamountexceededDescription
    from .maxcaptureamountexceeded_issue import MaxcaptureamountexceededIssue
    from .maxcapturecountexceeded import Maxcapturecountexceeded
    from .maxcapturecountexceeded_description import MaxcapturecountexceededDescription
    from .maxcapturecountexceeded_issue import MaxcapturecountexceededIssue
    from .maxnumberofrefundsexceeded import Maxnumberofrefundsexceeded
    from .maxnumberofrefundsexceeded_description import MaxnumberofrefundsexceededDescription
    from .merchant_payable_breakdown import MerchantPayableBreakdown
    from .missingrequiredparameter import Missingrequiredparameter
    from .missingrequiredparameter1 import Missingrequiredparameter1
    from .missingrequiredparameter1description import Missingrequiredparameter1Description
    from .missingrequiredparameter2 import Missingrequiredparameter2
    from .missingrequiredparameter_description import MissingrequiredparameterDescription
    from .money import Money
    from .net_amount_breakdown_item import NetAmountBreakdownItem
    from .network_transaction_reference import NetworkTransactionReference
    from .oauth_scope import OauthScope
    from .partialrefundnotallowed import Partialrefundnotallowed
    from .partialrefundnotallowed_description import PartialrefundnotallowedDescription
    from .payee_base import PayeeBase
    from .payeeaccountlockedorclosed import Payeeaccountlockedorclosed
    from .payeeaccountlockedorclosed1 import Payeeaccountlockedorclosed1
    from .payeeaccountlockedorclosed1description import Payeeaccountlockedorclosed1Description
    from .payeeaccountlockedorclosed2 import Payeeaccountlockedorclosed2
    from .payeeaccountlockedorclosed2description import Payeeaccountlockedorclosed2Description
    from .payeeaccountlockedorclosed_description import PayeeaccountlockedorclosedDescription
    from .payeeaccountlockedorclosed_issue import PayeeaccountlockedorclosedIssue
    from .payeeaccountrestricted import Payeeaccountrestricted
    from .payeeaccountrestricted1 import Payeeaccountrestricted1
    from .payeeaccountrestricted1description import Payeeaccountrestricted1Description
    from .payeeaccountrestricted2 import Payeeaccountrestricted2
    from .payeeaccountrestricted2description import Payeeaccountrestricted2Description
    from .payeeaccountrestricted_description import PayeeaccountrestrictedDescription
    from .payeeaccountrestricted_issue import PayeeaccountrestrictedIssue
    from .payeraccountlockedorclosed import Payeraccountlockedorclosed
    from .payeraccountlockedorclosed1 import Payeraccountlockedorclosed1
    from .payeraccountlockedorclosed1description import Payeraccountlockedorclosed1Description
    from .payeraccountlockedorclosed2 import Payeraccountlockedorclosed2
    from .payeraccountlockedorclosed2description import Payeraccountlockedorclosed2Description
    from .payeraccountlockedorclosed_description import PayeraccountlockedorclosedDescription
    from .payeraccountlockedorclosed_issue import PayeraccountlockedorclosedIssue
    from .payercannotpay import Payercannotpay
    from .payercannotpay1 import Payercannotpay1
    from .payercannotpay1description import Payercannotpay1Description
    from .payercannotpay_description import PayercannotpayDescription
    from .payercannotpay_issue import PayercannotpayIssue
    from .payment_instruction import PaymentInstruction
    from .payment_instruction2 import PaymentInstruction2
    from .pendingcapture import Pendingcapture
    from .pendingcapture_description import PendingcaptureDescription
    from .permissiondenied import Permissiondenied
    from .permissiondenied_description import PermissiondeniedDescription
    from .permissiondenied_issue import PermissiondeniedIssue
    from .platform_fee import PlatformFee
    from .platformfeeexceeded import Platformfeeexceeded
    from .platformfeeexceeded_description import PlatformfeeexceededDescription
    from .platformfeenotenabled import Platformfeenotenabled
    from .platformfeenotenabled_description import PlatformfeenotenabledDescription
    from .previouslycaptured import Previouslycaptured
    from .previouslycaptured_description import PreviouslycapturedDescription
    from .previouslyvoided import Previouslyvoided
    from .previouslyvoided_description import PreviouslyvoidedDescription
    from .previousrequestinprogress import Previousrequestinprogress
    from .previousrequestinprogress_description import PreviousrequestinprogressDescription
    from .previousrequestinprogress_issue import PreviousrequestinprogressIssue
    from .processor_response import ProcessorResponse
    from .processor_response_avs_code import ProcessorResponseAvsCode
    from .processor_response_cvv_code import ProcessorResponseCvvCode
    from .processor_response_payment_advice_code import ProcessorResponsePaymentAdviceCode
    from .processor_response_response_code import ProcessorResponseResponseCode
    from .reauthorizationnotsupported import Reauthorizationnotsupported
    from .reauthorizationnotsupported_description import ReauthorizationnotsupportedDescription
    from .refund import Refund
    from .refund_all_of2 import RefundAllOf2
    from .refund_status import RefundStatus
    from .refund_status_details import RefundStatusDetails
    from .refund_status_details_reason import RefundStatusDetailsReason
    from .refund_status_status import RefundStatusStatus
    from .refundamountexceeded import Refundamountexceeded
    from .refundamountexceeded_description import RefundamountexceededDescription
    from .refundamounttoolow import Refundamounttoolow
    from .refundamounttoolow_description import RefundamounttoolowDescription
    from .refundcapturecurrencymismatch import Refundcapturecurrencymismatch
    from .refundcapturecurrencymismatch_description import RefundcapturecurrencymismatchDescription
    from .refundfailedinsufficientfunds import Refundfailedinsufficientfunds
    from .refundfailedinsufficientfunds_description import RefundfailedinsufficientfundsDescription
    from .refundisrestricted import Refundisrestricted
    from .refundisrestricted_description import RefundisrestrictedDescription
    from .refundnotallowed import Refundnotallowed
    from .refundnotallowed_description import RefundnotallowedDescription
    from .refundnotpermittedduetochargeback import Refundnotpermittedduetochargeback
    from .refundnotpermittedduetochargeback_description import RefundnotpermittedduetochargebackDescription
    from .refundtimelimitexceeded import Refundtimelimitexceeded
    from .refundtimelimitexceeded_description import RefundtimelimitexceededDescription
    from .related_ids import RelatedIds
    from .seller_protection import SellerProtection
    from .seller_protection_dispute_categories_item import SellerProtectionDisputeCategoriesItem
    from .seller_protection_status import SellerProtectionStatus
    from .seller_receivable_breakdown import SellerReceivableBreakdown
    from .supplementary_data import SupplementaryData
    from .supplementary_purchase_data import SupplementaryPurchaseData
    from .transactiondisputed import Transactiondisputed
    from .transactiondisputed_description import TransactiondisputedDescription
    from .transactionrefused import Transactionrefused
    from .transactionrefused1 import Transactionrefused1
    from .transactionrefused1description import Transactionrefused1Description
    from .transactionrefused1issue import Transactionrefused1Issue
    from .transactionrefused2 import Transactionrefused2
    from .transactionrefused2description import Transactionrefused2Description
    from .transactionrefused_description import TransactionrefusedDescription
    from .transactionrefused_issue import TransactionrefusedIssue
_dynamic_imports: typing.Dict[str, str] = {
    "AccountId": ".account_id",
    "ActivityTimestamps": ".activity_timestamps",
    "Authcapturecurrencymismatch": ".authcapturecurrencymismatch",
    "AuthcapturecurrencymismatchDescription": ".authcapturecurrencymismatch_description",
    "AuthcapturecurrencymismatchIssue": ".authcapturecurrencymismatch_issue",
    "Authcurrencymismatch": ".authcurrencymismatch",
    "AuthcurrencymismatchDescription": ".authcurrencymismatch_description",
    "Authorization": ".authorization",
    "Authorization2": ".authorization2",
    "Authorization2AllOf2": ".authorization2all_of2",
    "AuthorizationAllOf2": ".authorization_all_of2",
    "AuthorizationStatus": ".authorization_status",
    "AuthorizationStatusDetails": ".authorization_status_details",
    "AuthorizationStatusDetailsReason": ".authorization_status_details_reason",
    "AuthorizationStatusStatus": ".authorization_status_status",
    "Authorizationalreadycaptured": ".authorizationalreadycaptured",
    "Authorizationalreadycaptured1": ".authorizationalreadycaptured1",
    "Authorizationalreadycaptured1Description": ".authorizationalreadycaptured1description",
    "AuthorizationalreadycapturedDescription": ".authorizationalreadycaptured_description",
    "AuthorizationalreadycapturedIssue": ".authorizationalreadycaptured_issue",
    "Authorizationdenied": ".authorizationdenied",
    "AuthorizationdeniedDescription": ".authorizationdenied_description",
    "AuthorizationdeniedIssue": ".authorizationdenied_issue",
    "Authorizationexpired": ".authorizationexpired",
    "AuthorizationexpiredDescription": ".authorizationexpired_description",
    "AuthorizationexpiredIssue": ".authorizationexpired_issue",
    "AuthorizationsReauthorize400": ".authorizations_reauthorize400",
    "AuthorizationsReauthorize422": ".authorizations_reauthorize422",
    "AuthorizationsVoid422": ".authorizations_void422",
    "Authorizationsreauthorize400Details": ".authorizationsreauthorize400details",
    "Authorizationsreauthorize400Details_InvalidParameterSyntax": ".authorizationsreauthorize400details",
    "Authorizationsreauthorize400Details_InvalidStringLength": ".authorizationsreauthorize400details",
    "Authorizationsreauthorize400Details_InvalidStringMaxLength": ".authorizationsreauthorize400details",
    "Authorizationsreauthorize400Details_MissingRequiredParameter": ".authorizationsreauthorize400details",
    "Authorizationsreauthorize422Details": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_AuthCurrencyMismatch": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_AuthorizationAlreadyCaptured": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_AuthorizationVoided": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_CannotBeZeroOrNegative": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_DecimalPrecision": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_DecimalsNotSupported": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_InvalidCurrencyCode": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_PayeeAccountLockedOrClosed": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_PayeeAccountRestricted": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_PayerAccountLockedOrClosed": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_PayerCannotPay": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_ReauthorizationNotSupported": ".authorizationsreauthorize422details",
    "Authorizationsreauthorize422Details_TransactionRefused": ".authorizationsreauthorize422details",
    "Authorizationsvoid422Details": ".authorizationsvoid422details",
    "Authorizationsvoid422Details_CannotBeVoided": ".authorizationsvoid422details",
    "Authorizationsvoid422Details_PreviouslyCaptured": ".authorizationsvoid422details",
    "Authorizationsvoid422Details_PreviouslyVoided": ".authorizationsvoid422details",
    "Authorizationvoided": ".authorizationvoided",
    "Authorizationvoided1": ".authorizationvoided1",
    "Authorizationvoided1Description": ".authorizationvoided1description",
    "AuthorizationvoidedDescription": ".authorizationvoided_description",
    "AuthorizationvoidedIssue": ".authorizationvoided_issue",
    "Cannotbenegative": ".cannotbenegative",
    "Cannotbevoided": ".cannotbevoided",
    "CannotbevoidedDescription": ".cannotbevoided_description",
    "Cannotbezeroornegative": ".cannotbezeroornegative",
    "Cannotbezeroornegative1": ".cannotbezeroornegative1",
    "Cannotbezeroornegative1Description": ".cannotbezeroornegative1description",
    "Cannotbezeroornegative2": ".cannotbezeroornegative2",
    "CannotbezeroornegativeDescription": ".cannotbezeroornegative_description",
    "CannotbezeroornegativeIssue": ".cannotbezeroornegative_issue",
    "Capture": ".capture",
    "Capture2": ".capture2",
    "Capture2AllOf2": ".capture2all_of2",
    "CaptureAllOf2": ".capture_all_of2",
    "CaptureRequestAllOf2": ".capture_request_all_of2",
    "CaptureStatus": ".capture_status",
    "CaptureStatusDetails": ".capture_status_details",
    "CaptureStatusDetailsReason": ".capture_status_details_reason",
    "CaptureStatusStatus": ".capture_status_status",
    "Capturefullyrefunded": ".capturefullyrefunded",
    "CapturefullyrefundedDescription": ".capturefullyrefunded_description",
    "CapturesRefund400": ".captures_refund400",
    "CapturesRefund422": ".captures_refund422",
    "Capturesrefund400Details": ".capturesrefund400details",
    "Capturesrefund400Details_InvalidParameterSyntax": ".capturesrefund400details",
    "Capturesrefund400Details_InvalidStringLength": ".capturesrefund400details",
    "Capturesrefund400Details_MissingRequiredParameter": ".capturesrefund400details",
    "Capturesrefund422Details": ".capturesrefund422details",
    "Capturesrefund422Details_CannotBeNegative": ".capturesrefund422details",
    "Capturesrefund422Details_CannotBeZeroOrNegative": ".capturesrefund422details",
    "Capturesrefund422Details_CaptureFullyRefunded": ".capturesrefund422details",
    "Capturesrefund422Details_CurrencyMismatch": ".capturesrefund422details",
    "Capturesrefund422Details_DecimalPrecision": ".capturesrefund422details",
    "Capturesrefund422Details_DecimalsNotSupported": ".capturesrefund422details",
    "Capturesrefund422Details_DuplicateInvoiceId": ".capturesrefund422details",
    "Capturesrefund422Details_InvalidCurrencyCode": ".capturesrefund422details",
    "Capturesrefund422Details_MaxNumberOfRefundsExceeded": ".capturesrefund422details",
    "Capturesrefund422Details_PartialRefundNotAllowed": ".capturesrefund422details",
    "Capturesrefund422Details_PayeeAccountLockedOrClosed": ".capturesrefund422details",
    "Capturesrefund422Details_PayeeAccountRestricted": ".capturesrefund422details",
    "Capturesrefund422Details_PayerAccountLockedOrClosed": ".capturesrefund422details",
    "Capturesrefund422Details_PendingCapture": ".capturesrefund422details",
    "Capturesrefund422Details_PlatformFeeExceeded": ".capturesrefund422details",
    "Capturesrefund422Details_PlatformFeeNotEnabled": ".capturesrefund422details",
    "Capturesrefund422Details_RefundAmountExceeded": ".capturesrefund422details",
    "Capturesrefund422Details_RefundAmountTooLow": ".capturesrefund422details",
    "Capturesrefund422Details_RefundCaptureCurrencyMismatch": ".capturesrefund422details",
    "Capturesrefund422Details_RefundFailedInsufficientFunds": ".capturesrefund422details",
    "Capturesrefund422Details_RefundIsRestricted": ".capturesrefund422details",
    "Capturesrefund422Details_RefundNotAllowed": ".capturesrefund422details",
    "Capturesrefund422Details_RefundNotPermittedDueToChargeback": ".capturesrefund422details",
    "Capturesrefund422Details_RefundTimeLimitExceeded": ".capturesrefund422details",
    "Capturesrefund422Details_TransactionDisputed": ".capturesrefund422details",
    "CardBrand": ".card_brand",
    "CurrencyCode": ".currency_code",
    "Currencymismatch": ".currencymismatch",
    "DateTime": ".date_time",
    "Decimalprecision": ".decimalprecision",
    "Decimalprecision1": ".decimalprecision1",
    "Decimalprecision1Description": ".decimalprecision1description",
    "Decimalprecision2": ".decimalprecision2",
    "DecimalprecisionDescription": ".decimalprecision_description",
    "DecimalprecisionIssue": ".decimalprecision_issue",
    "Decimalsnotsupported": ".decimalsnotsupported",
    "Decimalsnotsupported1": ".decimalsnotsupported1",
    "Decimalsnotsupported1Description": ".decimalsnotsupported1description",
    "Decimalsnotsupported2": ".decimalsnotsupported2",
    "DecimalsnotsupportedDescription": ".decimalsnotsupported_description",
    "DecimalsnotsupportedIssue": ".decimalsnotsupported_issue",
    "DisbursementMode": ".disbursement_mode",
    "Duplicateinvoiceid": ".duplicateinvoiceid",
    "Duplicateinvoiceid1": ".duplicateinvoiceid1",
    "Duplicateinvoiceid1Description": ".duplicateinvoiceid1description",
    "DuplicateinvoiceidDescription": ".duplicateinvoiceid_description",
    "DuplicateinvoiceidIssue": ".duplicateinvoiceid_issue",
    "Email": ".email",
    "Error400": ".error400",
    "Error400Message": ".error400message",
    "Error400Name": ".error400name",
    "Error401": ".error401",
    "Error401Message": ".error401message",
    "Error401Name": ".error401name",
    "Error403": ".error403",
    "Error403Message": ".error403message",
    "Error403Name": ".error403name",
    "Error404": ".error404",
    "Error404Message": ".error404message",
    "Error404Name": ".error404name",
    "Error409": ".error409",
    "Error409Message": ".error409message",
    "Error409Name": ".error409name",
    "Error415": ".error415",
    "Error415Message": ".error415message",
    "Error422": ".error422",
    "Error422Message": ".error422message",
    "Error422Name": ".error422name",
    "Error500": ".error500",
    "Error500Message": ".error500message",
    "Error503": ".error503",
    "Error503Message": ".error503message",
    "ErrorDefault": ".error_default",
    "ErrorDefault_AuthenticationFailure": ".error_default",
    "ErrorDefault_InternalServerError": ".error_default",
    "ErrorDefault_InvalidRequest": ".error_default",
    "ErrorDefault_NotAuthorized": ".error_default",
    "ErrorDefault_ResourceConflict": ".error_default",
    "ErrorDefault_ResourceNotFound": ".error_default",
    "ErrorDefault_ServiceUnavailable": ".error_default",
    "ErrorDefault_UnprocessableEntity": ".error_default",
    "ErrorDefault_UnsupportedMediaType": ".error_default",
    "ErrorDetails": ".error_details",
    "ErrorLinkDescription": ".error_link_description",
    "ErrorLinkDescriptionMethod": ".error_link_description_method",
    "ErrorLocation": ".error_location",
    "ExchangeRate": ".exchange_rate",
    "FourHundred": ".four_hundred",
    "FourHundredDetails": ".four_hundred_details",
    "FourHundredDetails_InvalidParameterSyntax": ".four_hundred_details",
    "FourHundredDetails_InvalidParameterValue": ".four_hundred_details",
    "FourHundredDetails_InvalidStringLength": ".four_hundred_details",
    "FourHundredDetails_InvalidStringMaxLength": ".four_hundred_details",
    "FourHundredDetails_MissingRequiredParameter": ".four_hundred_details",
    "FourHundredFour": ".four_hundred_four",
    "FourHundredFourDetails": ".four_hundred_four_details",
    "FourHundredNine": ".four_hundred_nine",
    "FourHundredNineDetails": ".four_hundred_nine_details",
    "FourHundredOne": ".four_hundred_one",
    "FourHundredOneDetails": ".four_hundred_one_details",
    "FourHundredThree": ".four_hundred_three",
    "FourHundredThreeDetails": ".four_hundred_three_details",
    "FourHundredTwentyTwo": ".four_hundred_twenty_two",
    "FourHundredTwentyTwoDetails": ".four_hundred_twenty_two_details",
    "InlineResponse400": ".inline_response400",
    "InlineResponse4001": ".inline_response4001",
    "InlineResponse4002": ".inline_response4002",
    "InlineResponse401": ".inline_response401",
    "InlineResponse403": ".inline_response403",
    "InlineResponse404": ".inline_response404",
    "InlineResponse409": ".inline_response409",
    "InlineResponse422": ".inline_response422",
    "InlineResponse4221": ".inline_response4221",
    "InlineResponse4222": ".inline_response4222",
    "InlineResponse4223": ".inline_response4223",
    "Invalidaccountstatus": ".invalidaccountstatus",
    "InvalidaccountstatusDescription": ".invalidaccountstatus_description",
    "InvalidaccountstatusIssue": ".invalidaccountstatus_issue",
    "Invalidcurrencycode": ".invalidcurrencycode",
    "Invalidcurrencycode1": ".invalidcurrencycode1",
    "Invalidcurrencycode1Description": ".invalidcurrencycode1description",
    "Invalidcurrencycode2": ".invalidcurrencycode2",
    "InvalidcurrencycodeDescription": ".invalidcurrencycode_description",
    "InvalidcurrencycodeIssue": ".invalidcurrencycode_issue",
    "Invalidparametersyntax": ".invalidparametersyntax",
    "Invalidparametersyntax1": ".invalidparametersyntax1",
    "Invalidparametersyntax1Description": ".invalidparametersyntax1description",
    "Invalidparametersyntax2": ".invalidparametersyntax2",
    "InvalidparametersyntaxDescription": ".invalidparametersyntax_description",
    "Invalidparametervalue": ".invalidparametervalue",
    "InvalidparametervalueDescription": ".invalidparametervalue_description",
    "Invalidresourceid": ".invalidresourceid",
    "InvalidresourceidDescription": ".invalidresourceid_description",
    "InvalidresourceidIssue": ".invalidresourceid_issue",
    "Invalidstringlength": ".invalidstringlength",
    "Invalidstringlength1": ".invalidstringlength1",
    "Invalidstringlength1Description": ".invalidstringlength1description",
    "Invalidstringlength2": ".invalidstringlength2",
    "InvalidstringlengthDescription": ".invalidstringlength_description",
    "Invalidstringmaxlength": ".invalidstringmaxlength",
    "Invalidstringmaxlength1": ".invalidstringmaxlength1",
    "Invalidstringmaxlength1Description": ".invalidstringmaxlength1description",
    "InvalidstringmaxlengthDescription": ".invalidstringmaxlength_description",
    "LinkDescription": ".link_description",
    "LinkDescriptionMethod": ".link_description_method",
    "Maxcaptureamountexceeded": ".maxcaptureamountexceeded",
    "MaxcaptureamountexceededDescription": ".maxcaptureamountexceeded_description",
    "MaxcaptureamountexceededIssue": ".maxcaptureamountexceeded_issue",
    "Maxcapturecountexceeded": ".maxcapturecountexceeded",
    "MaxcapturecountexceededDescription": ".maxcapturecountexceeded_description",
    "MaxcapturecountexceededIssue": ".maxcapturecountexceeded_issue",
    "Maxnumberofrefundsexceeded": ".maxnumberofrefundsexceeded",
    "MaxnumberofrefundsexceededDescription": ".maxnumberofrefundsexceeded_description",
    "MerchantPayableBreakdown": ".merchant_payable_breakdown",
    "Missingrequiredparameter": ".missingrequiredparameter",
    "Missingrequiredparameter1": ".missingrequiredparameter1",
    "Missingrequiredparameter1Description": ".missingrequiredparameter1description",
    "Missingrequiredparameter2": ".missingrequiredparameter2",
    "MissingrequiredparameterDescription": ".missingrequiredparameter_description",
    "Money": ".money",
    "NetAmountBreakdownItem": ".net_amount_breakdown_item",
    "NetworkTransactionReference": ".network_transaction_reference",
    "OauthScope": ".oauth_scope",
    "Partialrefundnotallowed": ".partialrefundnotallowed",
    "PartialrefundnotallowedDescription": ".partialrefundnotallowed_description",
    "PayeeBase": ".payee_base",
    "Payeeaccountlockedorclosed": ".payeeaccountlockedorclosed",
    "Payeeaccountlockedorclosed1": ".payeeaccountlockedorclosed1",
    "Payeeaccountlockedorclosed1Description": ".payeeaccountlockedorclosed1description",
    "Payeeaccountlockedorclosed2": ".payeeaccountlockedorclosed2",
    "Payeeaccountlockedorclosed2Description": ".payeeaccountlockedorclosed2description",
    "PayeeaccountlockedorclosedDescription": ".payeeaccountlockedorclosed_description",
    "PayeeaccountlockedorclosedIssue": ".payeeaccountlockedorclosed_issue",
    "Payeeaccountrestricted": ".payeeaccountrestricted",
    "Payeeaccountrestricted1": ".payeeaccountrestricted1",
    "Payeeaccountrestricted1Description": ".payeeaccountrestricted1description",
    "Payeeaccountrestricted2": ".payeeaccountrestricted2",
    "Payeeaccountrestricted2Description": ".payeeaccountrestricted2description",
    "PayeeaccountrestrictedDescription": ".payeeaccountrestricted_description",
    "PayeeaccountrestrictedIssue": ".payeeaccountrestricted_issue",
    "Payeraccountlockedorclosed": ".payeraccountlockedorclosed",
    "Payeraccountlockedorclosed1": ".payeraccountlockedorclosed1",
    "Payeraccountlockedorclosed1Description": ".payeraccountlockedorclosed1description",
    "Payeraccountlockedorclosed2": ".payeraccountlockedorclosed2",
    "Payeraccountlockedorclosed2Description": ".payeraccountlockedorclosed2description",
    "PayeraccountlockedorclosedDescription": ".payeraccountlockedorclosed_description",
    "PayeraccountlockedorclosedIssue": ".payeraccountlockedorclosed_issue",
    "Payercannotpay": ".payercannotpay",
    "Payercannotpay1": ".payercannotpay1",
    "Payercannotpay1Description": ".payercannotpay1description",
    "PayercannotpayDescription": ".payercannotpay_description",
    "PayercannotpayIssue": ".payercannotpay_issue",
    "PaymentInstruction": ".payment_instruction",
    "PaymentInstruction2": ".payment_instruction2",
    "Pendingcapture": ".pendingcapture",
    "PendingcaptureDescription": ".pendingcapture_description",
    "Permissiondenied": ".permissiondenied",
    "PermissiondeniedDescription": ".permissiondenied_description",
    "PermissiondeniedIssue": ".permissiondenied_issue",
    "PlatformFee": ".platform_fee",
    "Platformfeeexceeded": ".platformfeeexceeded",
    "PlatformfeeexceededDescription": ".platformfeeexceeded_description",
    "Platformfeenotenabled": ".platformfeenotenabled",
    "PlatformfeenotenabledDescription": ".platformfeenotenabled_description",
    "Previouslycaptured": ".previouslycaptured",
    "PreviouslycapturedDescription": ".previouslycaptured_description",
    "Previouslyvoided": ".previouslyvoided",
    "PreviouslyvoidedDescription": ".previouslyvoided_description",
    "Previousrequestinprogress": ".previousrequestinprogress",
    "PreviousrequestinprogressDescription": ".previousrequestinprogress_description",
    "PreviousrequestinprogressIssue": ".previousrequestinprogress_issue",
    "ProcessorResponse": ".processor_response",
    "ProcessorResponseAvsCode": ".processor_response_avs_code",
    "ProcessorResponseCvvCode": ".processor_response_cvv_code",
    "ProcessorResponsePaymentAdviceCode": ".processor_response_payment_advice_code",
    "ProcessorResponseResponseCode": ".processor_response_response_code",
    "Reauthorizationnotsupported": ".reauthorizationnotsupported",
    "ReauthorizationnotsupportedDescription": ".reauthorizationnotsupported_description",
    "Refund": ".refund",
    "RefundAllOf2": ".refund_all_of2",
    "RefundStatus": ".refund_status",
    "RefundStatusDetails": ".refund_status_details",
    "RefundStatusDetailsReason": ".refund_status_details_reason",
    "RefundStatusStatus": ".refund_status_status",
    "Refundamountexceeded": ".refundamountexceeded",
    "RefundamountexceededDescription": ".refundamountexceeded_description",
    "Refundamounttoolow": ".refundamounttoolow",
    "RefundamounttoolowDescription": ".refundamounttoolow_description",
    "Refundcapturecurrencymismatch": ".refundcapturecurrencymismatch",
    "RefundcapturecurrencymismatchDescription": ".refundcapturecurrencymismatch_description",
    "Refundfailedinsufficientfunds": ".refundfailedinsufficientfunds",
    "RefundfailedinsufficientfundsDescription": ".refundfailedinsufficientfunds_description",
    "Refundisrestricted": ".refundisrestricted",
    "RefundisrestrictedDescription": ".refundisrestricted_description",
    "Refundnotallowed": ".refundnotallowed",
    "RefundnotallowedDescription": ".refundnotallowed_description",
    "Refundnotpermittedduetochargeback": ".refundnotpermittedduetochargeback",
    "RefundnotpermittedduetochargebackDescription": ".refundnotpermittedduetochargeback_description",
    "Refundtimelimitexceeded": ".refundtimelimitexceeded",
    "RefundtimelimitexceededDescription": ".refundtimelimitexceeded_description",
    "RelatedIds": ".related_ids",
    "SellerProtection": ".seller_protection",
    "SellerProtectionDisputeCategoriesItem": ".seller_protection_dispute_categories_item",
    "SellerProtectionStatus": ".seller_protection_status",
    "SellerReceivableBreakdown": ".seller_receivable_breakdown",
    "SupplementaryData": ".supplementary_data",
    "SupplementaryPurchaseData": ".supplementary_purchase_data",
    "Transactiondisputed": ".transactiondisputed",
    "TransactiondisputedDescription": ".transactiondisputed_description",
    "Transactionrefused": ".transactionrefused",
    "Transactionrefused1": ".transactionrefused1",
    "Transactionrefused1Description": ".transactionrefused1description",
    "Transactionrefused1Issue": ".transactionrefused1issue",
    "Transactionrefused2": ".transactionrefused2",
    "Transactionrefused2Description": ".transactionrefused2description",
    "TransactionrefusedDescription": ".transactionrefused_description",
    "TransactionrefusedIssue": ".transactionrefused_issue",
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
    "AccountId",
    "ActivityTimestamps",
    "Authcapturecurrencymismatch",
    "AuthcapturecurrencymismatchDescription",
    "AuthcapturecurrencymismatchIssue",
    "Authcurrencymismatch",
    "AuthcurrencymismatchDescription",
    "Authorization",
    "Authorization2",
    "Authorization2AllOf2",
    "AuthorizationAllOf2",
    "AuthorizationStatus",
    "AuthorizationStatusDetails",
    "AuthorizationStatusDetailsReason",
    "AuthorizationStatusStatus",
    "Authorizationalreadycaptured",
    "Authorizationalreadycaptured1",
    "Authorizationalreadycaptured1Description",
    "AuthorizationalreadycapturedDescription",
    "AuthorizationalreadycapturedIssue",
    "Authorizationdenied",
    "AuthorizationdeniedDescription",
    "AuthorizationdeniedIssue",
    "Authorizationexpired",
    "AuthorizationexpiredDescription",
    "AuthorizationexpiredIssue",
    "AuthorizationsReauthorize400",
    "AuthorizationsReauthorize422",
    "AuthorizationsVoid422",
    "Authorizationsreauthorize400Details",
    "Authorizationsreauthorize400Details_InvalidParameterSyntax",
    "Authorizationsreauthorize400Details_InvalidStringLength",
    "Authorizationsreauthorize400Details_InvalidStringMaxLength",
    "Authorizationsreauthorize400Details_MissingRequiredParameter",
    "Authorizationsreauthorize422Details",
    "Authorizationsreauthorize422Details_AuthCurrencyMismatch",
    "Authorizationsreauthorize422Details_AuthorizationAlreadyCaptured",
    "Authorizationsreauthorize422Details_AuthorizationVoided",
    "Authorizationsreauthorize422Details_CannotBeZeroOrNegative",
    "Authorizationsreauthorize422Details_DecimalPrecision",
    "Authorizationsreauthorize422Details_DecimalsNotSupported",
    "Authorizationsreauthorize422Details_InvalidCurrencyCode",
    "Authorizationsreauthorize422Details_PayeeAccountLockedOrClosed",
    "Authorizationsreauthorize422Details_PayeeAccountRestricted",
    "Authorizationsreauthorize422Details_PayerAccountLockedOrClosed",
    "Authorizationsreauthorize422Details_PayerCannotPay",
    "Authorizationsreauthorize422Details_ReauthorizationNotSupported",
    "Authorizationsreauthorize422Details_TransactionRefused",
    "Authorizationsvoid422Details",
    "Authorizationsvoid422Details_CannotBeVoided",
    "Authorizationsvoid422Details_PreviouslyCaptured",
    "Authorizationsvoid422Details_PreviouslyVoided",
    "Authorizationvoided",
    "Authorizationvoided1",
    "Authorizationvoided1Description",
    "AuthorizationvoidedDescription",
    "AuthorizationvoidedIssue",
    "Cannotbenegative",
    "Cannotbevoided",
    "CannotbevoidedDescription",
    "Cannotbezeroornegative",
    "Cannotbezeroornegative1",
    "Cannotbezeroornegative1Description",
    "Cannotbezeroornegative2",
    "CannotbezeroornegativeDescription",
    "CannotbezeroornegativeIssue",
    "Capture",
    "Capture2",
    "Capture2AllOf2",
    "CaptureAllOf2",
    "CaptureRequestAllOf2",
    "CaptureStatus",
    "CaptureStatusDetails",
    "CaptureStatusDetailsReason",
    "CaptureStatusStatus",
    "Capturefullyrefunded",
    "CapturefullyrefundedDescription",
    "CapturesRefund400",
    "CapturesRefund422",
    "Capturesrefund400Details",
    "Capturesrefund400Details_InvalidParameterSyntax",
    "Capturesrefund400Details_InvalidStringLength",
    "Capturesrefund400Details_MissingRequiredParameter",
    "Capturesrefund422Details",
    "Capturesrefund422Details_CannotBeNegative",
    "Capturesrefund422Details_CannotBeZeroOrNegative",
    "Capturesrefund422Details_CaptureFullyRefunded",
    "Capturesrefund422Details_CurrencyMismatch",
    "Capturesrefund422Details_DecimalPrecision",
    "Capturesrefund422Details_DecimalsNotSupported",
    "Capturesrefund422Details_DuplicateInvoiceId",
    "Capturesrefund422Details_InvalidCurrencyCode",
    "Capturesrefund422Details_MaxNumberOfRefundsExceeded",
    "Capturesrefund422Details_PartialRefundNotAllowed",
    "Capturesrefund422Details_PayeeAccountLockedOrClosed",
    "Capturesrefund422Details_PayeeAccountRestricted",
    "Capturesrefund422Details_PayerAccountLockedOrClosed",
    "Capturesrefund422Details_PendingCapture",
    "Capturesrefund422Details_PlatformFeeExceeded",
    "Capturesrefund422Details_PlatformFeeNotEnabled",
    "Capturesrefund422Details_RefundAmountExceeded",
    "Capturesrefund422Details_RefundAmountTooLow",
    "Capturesrefund422Details_RefundCaptureCurrencyMismatch",
    "Capturesrefund422Details_RefundFailedInsufficientFunds",
    "Capturesrefund422Details_RefundIsRestricted",
    "Capturesrefund422Details_RefundNotAllowed",
    "Capturesrefund422Details_RefundNotPermittedDueToChargeback",
    "Capturesrefund422Details_RefundTimeLimitExceeded",
    "Capturesrefund422Details_TransactionDisputed",
    "CardBrand",
    "CurrencyCode",
    "Currencymismatch",
    "DateTime",
    "Decimalprecision",
    "Decimalprecision1",
    "Decimalprecision1Description",
    "Decimalprecision2",
    "DecimalprecisionDescription",
    "DecimalprecisionIssue",
    "Decimalsnotsupported",
    "Decimalsnotsupported1",
    "Decimalsnotsupported1Description",
    "Decimalsnotsupported2",
    "DecimalsnotsupportedDescription",
    "DecimalsnotsupportedIssue",
    "DisbursementMode",
    "Duplicateinvoiceid",
    "Duplicateinvoiceid1",
    "Duplicateinvoiceid1Description",
    "DuplicateinvoiceidDescription",
    "DuplicateinvoiceidIssue",
    "Email",
    "Error400",
    "Error400Message",
    "Error400Name",
    "Error401",
    "Error401Message",
    "Error401Name",
    "Error403",
    "Error403Message",
    "Error403Name",
    "Error404",
    "Error404Message",
    "Error404Name",
    "Error409",
    "Error409Message",
    "Error409Name",
    "Error415",
    "Error415Message",
    "Error422",
    "Error422Message",
    "Error422Name",
    "Error500",
    "Error500Message",
    "Error503",
    "Error503Message",
    "ErrorDefault",
    "ErrorDefault_AuthenticationFailure",
    "ErrorDefault_InternalServerError",
    "ErrorDefault_InvalidRequest",
    "ErrorDefault_NotAuthorized",
    "ErrorDefault_ResourceConflict",
    "ErrorDefault_ResourceNotFound",
    "ErrorDefault_ServiceUnavailable",
    "ErrorDefault_UnprocessableEntity",
    "ErrorDefault_UnsupportedMediaType",
    "ErrorDetails",
    "ErrorLinkDescription",
    "ErrorLinkDescriptionMethod",
    "ErrorLocation",
    "ExchangeRate",
    "FourHundred",
    "FourHundredDetails",
    "FourHundredDetails_InvalidParameterSyntax",
    "FourHundredDetails_InvalidParameterValue",
    "FourHundredDetails_InvalidStringLength",
    "FourHundredDetails_InvalidStringMaxLength",
    "FourHundredDetails_MissingRequiredParameter",
    "FourHundredFour",
    "FourHundredFourDetails",
    "FourHundredNine",
    "FourHundredNineDetails",
    "FourHundredOne",
    "FourHundredOneDetails",
    "FourHundredThree",
    "FourHundredThreeDetails",
    "FourHundredTwentyTwo",
    "FourHundredTwentyTwoDetails",
    "InlineResponse400",
    "InlineResponse4001",
    "InlineResponse4002",
    "InlineResponse401",
    "InlineResponse403",
    "InlineResponse404",
    "InlineResponse409",
    "InlineResponse422",
    "InlineResponse4221",
    "InlineResponse4222",
    "InlineResponse4223",
    "Invalidaccountstatus",
    "InvalidaccountstatusDescription",
    "InvalidaccountstatusIssue",
    "Invalidcurrencycode",
    "Invalidcurrencycode1",
    "Invalidcurrencycode1Description",
    "Invalidcurrencycode2",
    "InvalidcurrencycodeDescription",
    "InvalidcurrencycodeIssue",
    "Invalidparametersyntax",
    "Invalidparametersyntax1",
    "Invalidparametersyntax1Description",
    "Invalidparametersyntax2",
    "InvalidparametersyntaxDescription",
    "Invalidparametervalue",
    "InvalidparametervalueDescription",
    "Invalidresourceid",
    "InvalidresourceidDescription",
    "InvalidresourceidIssue",
    "Invalidstringlength",
    "Invalidstringlength1",
    "Invalidstringlength1Description",
    "Invalidstringlength2",
    "InvalidstringlengthDescription",
    "Invalidstringmaxlength",
    "Invalidstringmaxlength1",
    "Invalidstringmaxlength1Description",
    "InvalidstringmaxlengthDescription",
    "LinkDescription",
    "LinkDescriptionMethod",
    "Maxcaptureamountexceeded",
    "MaxcaptureamountexceededDescription",
    "MaxcaptureamountexceededIssue",
    "Maxcapturecountexceeded",
    "MaxcapturecountexceededDescription",
    "MaxcapturecountexceededIssue",
    "Maxnumberofrefundsexceeded",
    "MaxnumberofrefundsexceededDescription",
    "MerchantPayableBreakdown",
    "Missingrequiredparameter",
    "Missingrequiredparameter1",
    "Missingrequiredparameter1Description",
    "Missingrequiredparameter2",
    "MissingrequiredparameterDescription",
    "Money",
    "NetAmountBreakdownItem",
    "NetworkTransactionReference",
    "OauthScope",
    "Partialrefundnotallowed",
    "PartialrefundnotallowedDescription",
    "PayeeBase",
    "Payeeaccountlockedorclosed",
    "Payeeaccountlockedorclosed1",
    "Payeeaccountlockedorclosed1Description",
    "Payeeaccountlockedorclosed2",
    "Payeeaccountlockedorclosed2Description",
    "PayeeaccountlockedorclosedDescription",
    "PayeeaccountlockedorclosedIssue",
    "Payeeaccountrestricted",
    "Payeeaccountrestricted1",
    "Payeeaccountrestricted1Description",
    "Payeeaccountrestricted2",
    "Payeeaccountrestricted2Description",
    "PayeeaccountrestrictedDescription",
    "PayeeaccountrestrictedIssue",
    "Payeraccountlockedorclosed",
    "Payeraccountlockedorclosed1",
    "Payeraccountlockedorclosed1Description",
    "Payeraccountlockedorclosed2",
    "Payeraccountlockedorclosed2Description",
    "PayeraccountlockedorclosedDescription",
    "PayeraccountlockedorclosedIssue",
    "Payercannotpay",
    "Payercannotpay1",
    "Payercannotpay1Description",
    "PayercannotpayDescription",
    "PayercannotpayIssue",
    "PaymentInstruction",
    "PaymentInstruction2",
    "Pendingcapture",
    "PendingcaptureDescription",
    "Permissiondenied",
    "PermissiondeniedDescription",
    "PermissiondeniedIssue",
    "PlatformFee",
    "Platformfeeexceeded",
    "PlatformfeeexceededDescription",
    "Platformfeenotenabled",
    "PlatformfeenotenabledDescription",
    "Previouslycaptured",
    "PreviouslycapturedDescription",
    "Previouslyvoided",
    "PreviouslyvoidedDescription",
    "Previousrequestinprogress",
    "PreviousrequestinprogressDescription",
    "PreviousrequestinprogressIssue",
    "ProcessorResponse",
    "ProcessorResponseAvsCode",
    "ProcessorResponseCvvCode",
    "ProcessorResponsePaymentAdviceCode",
    "ProcessorResponseResponseCode",
    "Reauthorizationnotsupported",
    "ReauthorizationnotsupportedDescription",
    "Refund",
    "RefundAllOf2",
    "RefundStatus",
    "RefundStatusDetails",
    "RefundStatusDetailsReason",
    "RefundStatusStatus",
    "Refundamountexceeded",
    "RefundamountexceededDescription",
    "Refundamounttoolow",
    "RefundamounttoolowDescription",
    "Refundcapturecurrencymismatch",
    "RefundcapturecurrencymismatchDescription",
    "Refundfailedinsufficientfunds",
    "RefundfailedinsufficientfundsDescription",
    "Refundisrestricted",
    "RefundisrestrictedDescription",
    "Refundnotallowed",
    "RefundnotallowedDescription",
    "Refundnotpermittedduetochargeback",
    "RefundnotpermittedduetochargebackDescription",
    "Refundtimelimitexceeded",
    "RefundtimelimitexceededDescription",
    "RelatedIds",
    "SellerProtection",
    "SellerProtectionDisputeCategoriesItem",
    "SellerProtectionStatus",
    "SellerReceivableBreakdown",
    "SupplementaryData",
    "SupplementaryPurchaseData",
    "Transactiondisputed",
    "TransactiondisputedDescription",
    "Transactionrefused",
    "Transactionrefused1",
    "Transactionrefused1Description",
    "Transactionrefused1Issue",
    "Transactionrefused2",
    "Transactionrefused2Description",
    "TransactionrefusedDescription",
    "TransactionrefusedIssue",
]
