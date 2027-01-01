

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authcurrencymismatch_description import AuthcurrencymismatchDescription
from .authorizationalreadycaptured1description import Authorizationalreadycaptured1Description
from .authorizationvoided1description import Authorizationvoided1Description
from .cannotbezeroornegative1description import Cannotbezeroornegative1Description
from .decimalprecision1description import Decimalprecision1Description
from .decimalsnotsupported1description import Decimalsnotsupported1Description
from .invalidcurrencycode1description import Invalidcurrencycode1Description
from .payeeaccountlockedorclosed1description import Payeeaccountlockedorclosed1Description
from .payeeaccountrestricted1description import Payeeaccountrestricted1Description
from .payeraccountlockedorclosed1description import Payeraccountlockedorclosed1Description
from .payercannotpay1description import Payercannotpay1Description
from .reauthorizationnotsupported_description import ReauthorizationnotsupportedDescription
from .transactionrefused2description import Transactionrefused2Description


class Authorizationsreauthorize422Details_InvalidCurrencyCode(UniversalBaseModel):
    issue: typing.Literal["INVALID_CURRENCY_CODE"] = "INVALID_CURRENCY_CODE"
    description: typing.Optional[Invalidcurrencycode1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_CannotBeZeroOrNegative(UniversalBaseModel):
    issue: typing.Literal["CANNOT_BE_ZERO_OR_NEGATIVE"] = "CANNOT_BE_ZERO_OR_NEGATIVE"
    description: typing.Optional[Cannotbezeroornegative1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_DecimalPrecision(UniversalBaseModel):
    issue: typing.Literal["DECIMAL_PRECISION"] = "DECIMAL_PRECISION"
    description: typing.Optional[Decimalprecision1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_DecimalsNotSupported(UniversalBaseModel):
    issue: typing.Literal["DECIMALS_NOT_SUPPORTED"] = "DECIMALS_NOT_SUPPORTED"
    description: typing.Optional[Decimalsnotsupported1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_TransactionRefused(UniversalBaseModel):
    issue: typing.Literal["TRANSACTION_REFUSED"] = "TRANSACTION_REFUSED"
    description: typing.Optional[Transactionrefused2Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_AuthorizationVoided(UniversalBaseModel):
    issue: typing.Literal["AUTHORIZATION_VOIDED"] = "AUTHORIZATION_VOIDED"
    description: typing.Optional[Authorizationvoided1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_PayerCannotPay(UniversalBaseModel):
    issue: typing.Literal["PAYER_CANNOT_PAY"] = "PAYER_CANNOT_PAY"
    description: typing.Optional[Payercannotpay1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_AuthorizationAlreadyCaptured(UniversalBaseModel):
    issue: typing.Literal["AUTHORIZATION_ALREADY_CAPTURED"] = "AUTHORIZATION_ALREADY_CAPTURED"
    description: typing.Optional[Authorizationalreadycaptured1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_PayeeAccountLockedOrClosed(UniversalBaseModel):
    issue: typing.Literal["PAYEE_ACCOUNT_LOCKED_OR_CLOSED"] = "PAYEE_ACCOUNT_LOCKED_OR_CLOSED"
    description: typing.Optional[Payeeaccountlockedorclosed1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_PayerAccountLockedOrClosed(UniversalBaseModel):
    issue: typing.Literal["PAYER_ACCOUNT_LOCKED_OR_CLOSED"] = "PAYER_ACCOUNT_LOCKED_OR_CLOSED"
    description: typing.Optional[Payeraccountlockedorclosed1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_PayeeAccountRestricted(UniversalBaseModel):
    issue: typing.Literal["PAYEE_ACCOUNT_RESTRICTED"] = "PAYEE_ACCOUNT_RESTRICTED"
    description: typing.Optional[Payeeaccountrestricted1Description] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_ReauthorizationNotSupported(UniversalBaseModel):
    issue: typing.Literal["REAUTHORIZATION_NOT_SUPPORTED"] = "REAUTHORIZATION_NOT_SUPPORTED"
    description: typing.Optional[ReauthorizationnotsupportedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsreauthorize422Details_AuthCurrencyMismatch(UniversalBaseModel):
    issue: typing.Literal["AUTH_CURRENCY_MISMATCH"] = "AUTH_CURRENCY_MISMATCH"
    description: typing.Optional[AuthcurrencymismatchDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Authorizationsreauthorize422Details = typing_extensions.Annotated[
    typing.Union[
        Authorizationsreauthorize422Details_InvalidCurrencyCode,
        Authorizationsreauthorize422Details_CannotBeZeroOrNegative,
        Authorizationsreauthorize422Details_DecimalPrecision,
        Authorizationsreauthorize422Details_DecimalsNotSupported,
        Authorizationsreauthorize422Details_TransactionRefused,
        Authorizationsreauthorize422Details_AuthorizationVoided,
        Authorizationsreauthorize422Details_PayerCannotPay,
        Authorizationsreauthorize422Details_AuthorizationAlreadyCaptured,
        Authorizationsreauthorize422Details_PayeeAccountLockedOrClosed,
        Authorizationsreauthorize422Details_PayerAccountLockedOrClosed,
        Authorizationsreauthorize422Details_PayeeAccountRestricted,
        Authorizationsreauthorize422Details_ReauthorizationNotSupported,
        Authorizationsreauthorize422Details_AuthCurrencyMismatch,
    ],
    pydantic.Field(discriminator="issue"),
]
