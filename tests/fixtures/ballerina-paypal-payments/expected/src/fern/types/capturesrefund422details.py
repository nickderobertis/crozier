

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .capturefullyrefunded_description import CapturefullyrefundedDescription
from .duplicateinvoiceid1description import Duplicateinvoiceid1Description
from .maxnumberofrefundsexceeded_description import MaxnumberofrefundsexceededDescription
from .partialrefundnotallowed_description import PartialrefundnotallowedDescription
from .payeeaccountlockedorclosed2description import Payeeaccountlockedorclosed2Description
from .payeeaccountrestricted2description import Payeeaccountrestricted2Description
from .payeraccountlockedorclosed2description import Payeraccountlockedorclosed2Description
from .pendingcapture_description import PendingcaptureDescription
from .platformfeeexceeded_description import PlatformfeeexceededDescription
from .platformfeenotenabled_description import PlatformfeenotenabledDescription
from .refundamountexceeded_description import RefundamountexceededDescription
from .refundamounttoolow_description import RefundamounttoolowDescription
from .refundcapturecurrencymismatch_description import RefundcapturecurrencymismatchDescription
from .refundfailedinsufficientfunds_description import RefundfailedinsufficientfundsDescription
from .refundisrestricted_description import RefundisrestrictedDescription
from .refundnotallowed_description import RefundnotallowedDescription
from .refundnotpermittedduetochargeback_description import RefundnotpermittedduetochargebackDescription
from .refundtimelimitexceeded_description import RefundtimelimitexceededDescription
from .transactiondisputed_description import TransactiondisputedDescription


class Capturesrefund422Details_CannotBeZeroOrNegative(UniversalBaseModel):
    issue: typing.Literal["CANNOT_BE_ZERO_OR_NEGATIVE"] = "CANNOT_BE_ZERO_OR_NEGATIVE"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_DecimalPrecision(UniversalBaseModel):
    issue: typing.Literal["DECIMAL_PRECISION"] = "DECIMAL_PRECISION"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_DecimalsNotSupported(UniversalBaseModel):
    issue: typing.Literal["DECIMALS_NOT_SUPPORTED"] = "DECIMALS_NOT_SUPPORTED"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_InvalidCurrencyCode(UniversalBaseModel):
    issue: typing.Literal["INVALID_CURRENCY_CODE"] = "INVALID_CURRENCY_CODE"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_CurrencyMismatch(UniversalBaseModel):
    issue: typing.Literal["CURRENCY_MISMATCH"] = "CURRENCY_MISMATCH"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_CannotBeNegative(UniversalBaseModel):
    issue: typing.Literal["CANNOT_BE_NEGATIVE"] = "CANNOT_BE_NEGATIVE"
    description: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_CaptureFullyRefunded(UniversalBaseModel):
    issue: typing.Literal["CAPTURE_FULLY_REFUNDED"] = "CAPTURE_FULLY_REFUNDED"
    description: typing.Optional[CapturefullyrefundedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundCaptureCurrencyMismatch(UniversalBaseModel):
    issue: typing.Literal["REFUND_CAPTURE_CURRENCY_MISMATCH"] = "REFUND_CAPTURE_CURRENCY_MISMATCH"
    description: typing.Optional[RefundcapturecurrencymismatchDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundNotAllowed(UniversalBaseModel):
    issue: typing.Literal["REFUND_NOT_ALLOWED"] = "REFUND_NOT_ALLOWED"
    description: typing.Optional[RefundnotallowedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundTimeLimitExceeded(UniversalBaseModel):
    issue: typing.Literal["REFUND_TIME_LIMIT_EXCEEDED"] = "REFUND_TIME_LIMIT_EXCEEDED"
    description: typing.Optional[RefundtimelimitexceededDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundAmountExceeded(UniversalBaseModel):
    issue: typing.Literal["REFUND_AMOUNT_EXCEEDED"] = "REFUND_AMOUNT_EXCEEDED"
    description: typing.Optional[RefundamountexceededDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundAmountTooLow(UniversalBaseModel):
    issue: typing.Literal["REFUND_AMOUNT_TOO_LOW"] = "REFUND_AMOUNT_TOO_LOW"
    description: typing.Optional[RefundamounttoolowDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundFailedInsufficientFunds(UniversalBaseModel):
    issue: typing.Literal["REFUND_FAILED_INSUFFICIENT_FUNDS"] = "REFUND_FAILED_INSUFFICIENT_FUNDS"
    description: typing.Optional[RefundfailedinsufficientfundsDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_PartialRefundNotAllowed(UniversalBaseModel):
    issue: typing.Literal["PARTIAL_REFUND_NOT_ALLOWED"] = "PARTIAL_REFUND_NOT_ALLOWED"
    description: typing.Optional[PartialrefundnotallowedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_MaxNumberOfRefundsExceeded(UniversalBaseModel):
    issue: typing.Literal["MAX_NUMBER_OF_REFUNDS_EXCEEDED"] = "MAX_NUMBER_OF_REFUNDS_EXCEEDED"
    description: typing.Optional[MaxnumberofrefundsexceededDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_PendingCapture(UniversalBaseModel):
    issue: typing.Literal["PENDING_CAPTURE"] = "PENDING_CAPTURE"
    description: typing.Optional[PendingcaptureDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_DuplicateInvoiceId(UniversalBaseModel):
    issue: typing.Literal["DUPLICATE_INVOICE_ID"] = "DUPLICATE_INVOICE_ID"
    description: typing.Optional[Duplicateinvoiceid1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_PayeeAccountLockedOrClosed(UniversalBaseModel):
    issue: typing.Literal["PAYEE_ACCOUNT_LOCKED_OR_CLOSED"] = "PAYEE_ACCOUNT_LOCKED_OR_CLOSED"
    description: typing.Optional[Payeeaccountlockedorclosed2Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_PayerAccountLockedOrClosed(UniversalBaseModel):
    issue: typing.Literal["PAYER_ACCOUNT_LOCKED_OR_CLOSED"] = "PAYER_ACCOUNT_LOCKED_OR_CLOSED"
    description: typing.Optional[Payeraccountlockedorclosed2Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_PayeeAccountRestricted(UniversalBaseModel):
    issue: typing.Literal["PAYEE_ACCOUNT_RESTRICTED"] = "PAYEE_ACCOUNT_RESTRICTED"
    description: typing.Optional[Payeeaccountrestricted2Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundNotPermittedDueToChargeback(UniversalBaseModel):
    issue: typing.Literal["REFUND_NOT_PERMITTED_DUE_TO_CHARGEBACK"] = "REFUND_NOT_PERMITTED_DUE_TO_CHARGEBACK"
    description: typing.Optional[RefundnotpermittedduetochargebackDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_TransactionDisputed(UniversalBaseModel):
    issue: typing.Literal["TRANSACTION_DISPUTED"] = "TRANSACTION_DISPUTED"
    description: typing.Optional[TransactiondisputedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_PlatformFeeExceeded(UniversalBaseModel):
    issue: typing.Literal["PLATFORM_FEE_EXCEEDED"] = "PLATFORM_FEE_EXCEEDED"
    description: typing.Optional[PlatformfeeexceededDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_RefundIsRestricted(UniversalBaseModel):
    issue: typing.Literal["REFUND_IS_RESTRICTED"] = "REFUND_IS_RESTRICTED"
    description: typing.Optional[RefundisrestrictedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Capturesrefund422Details_PlatformFeeNotEnabled(UniversalBaseModel):
    issue: typing.Literal["PLATFORM_FEE_NOT_ENABLED"] = "PLATFORM_FEE_NOT_ENABLED"
    description: typing.Optional[PlatformfeenotenabledDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Capturesrefund422Details = typing_extensions.Annotated[
    typing.Union[
        Capturesrefund422Details_CannotBeZeroOrNegative,
        Capturesrefund422Details_DecimalPrecision,
        Capturesrefund422Details_DecimalsNotSupported,
        Capturesrefund422Details_InvalidCurrencyCode,
        Capturesrefund422Details_CurrencyMismatch,
        Capturesrefund422Details_CannotBeNegative,
        Capturesrefund422Details_CaptureFullyRefunded,
        Capturesrefund422Details_RefundCaptureCurrencyMismatch,
        Capturesrefund422Details_RefundNotAllowed,
        Capturesrefund422Details_RefundTimeLimitExceeded,
        Capturesrefund422Details_RefundAmountExceeded,
        Capturesrefund422Details_RefundAmountTooLow,
        Capturesrefund422Details_RefundFailedInsufficientFunds,
        Capturesrefund422Details_PartialRefundNotAllowed,
        Capturesrefund422Details_MaxNumberOfRefundsExceeded,
        Capturesrefund422Details_PendingCapture,
        Capturesrefund422Details_DuplicateInvoiceId,
        Capturesrefund422Details_PayeeAccountLockedOrClosed,
        Capturesrefund422Details_PayerAccountLockedOrClosed,
        Capturesrefund422Details_PayeeAccountRestricted,
        Capturesrefund422Details_RefundNotPermittedDueToChargeback,
        Capturesrefund422Details_TransactionDisputed,
        Capturesrefund422Details_PlatformFeeExceeded,
        Capturesrefund422Details_RefundIsRestricted,
        Capturesrefund422Details_PlatformFeeNotEnabled,
    ],
    pydantic.Field(discriminator="issue"),
]
