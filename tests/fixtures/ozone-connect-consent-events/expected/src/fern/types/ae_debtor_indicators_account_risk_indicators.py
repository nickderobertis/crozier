

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_account_risk_indicators_suspicious_activity import (
    AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity,
)
from .ae_debtor_indicators_account_risk_indicators_transaction_history import (
    AeDebtorIndicatorsAccountRiskIndicatorsTransactionHistory,
)


class AeDebtorIndicatorsAccountRiskIndicators(UniversalBaseModel):
    """
    Risk indicators related to the account
    """

    user_onboarding_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="UserOnboardingDateTime"),
        pydantic.Field(
            alias="UserOnboardingDateTime",
            description="The exact date and time when the User account was activated with the TPP.",
        ),
    ] = None
    """
    The exact date and time when the User account was activated with the TPP.
    """

    last_account_change_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="LastAccountChangeDate"),
        pydantic.Field(alias="LastAccountChangeDate", description="Date that the User's account was last changed"),
    ] = None
    """
    Date that the User's account was last changed
    """

    last_password_change_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="LastPasswordChangeDate"),
        pydantic.Field(alias="LastPasswordChangeDate", description="Date of the last password change by the User"),
    ] = None
    """
    Date of the last password change by the User
    """

    suspicious_activity: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAccountRiskIndicatorsSuspiciousActivity],
        FieldMetadata(alias="SuspiciousActivity"),
        pydantic.Field(
            alias="SuspiciousActivity", description="Indicates any suspicious activity associated with the account"
        ),
    ] = None
    """
    Indicates any suspicious activity associated with the account
    """

    transaction_history: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAccountRiskIndicatorsTransactionHistory],
        FieldMetadata(alias="TransactionHistory"),
        pydantic.Field(alias="TransactionHistory"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
