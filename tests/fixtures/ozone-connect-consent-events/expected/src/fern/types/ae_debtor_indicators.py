

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_account_risk_indicators import AeDebtorIndicatorsAccountRiskIndicators
from .ae_debtor_indicators_app_information import AeDebtorIndicatorsAppInformation
from .ae_debtor_indicators_authentication import AeDebtorIndicatorsAuthentication
from .ae_debtor_indicators_biometric_capabilities import AeDebtorIndicatorsBiometricCapabilities
from .ae_debtor_indicators_browser_information import AeDebtorIndicatorsBrowserInformation
from .ae_debtor_indicators_device_information import AeDebtorIndicatorsDeviceInformation
from .ae_debtor_indicators_geo_location import AeDebtorIndicatorsGeoLocation
from .ae_debtor_indicators_supplementary_data import AeDebtorIndicatorsSupplementaryData
from .ae_debtor_indicators_user_behavior import AeDebtorIndicatorsUserBehavior
from .ae_debtor_indicators_user_name import AeDebtorIndicatorsUserName


class AeDebtorIndicators(UniversalBaseModel):
    """
    Debtor (User) Indicators
    """

    authentication: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthentication],
        FieldMetadata(alias="Authentication"),
        pydantic.Field(
            alias="Authentication",
            description="The authentication method used by the User to access their account with the TPP",
        ),
    ] = None
    """
    The authentication method used by the User to access their account with the TPP
    """

    user_name: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsUserName],
        FieldMetadata(alias="UserName"),
        pydantic.Field(alias="UserName", description="The Name of the User initiating the Payment"),
    ] = None
    """
    The Name of the User initiating the Payment
    """

    geo_location: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsGeoLocation],
        FieldMetadata(alias="GeoLocation"),
        pydantic.Field(
            alias="GeoLocation",
            description="GPS to identify and track the whereabouts of the connected electronic device.",
        ),
    ] = None
    """
    GPS to identify and track the whereabouts of the connected electronic device.
    """

    device_information: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsDeviceInformation],
        FieldMetadata(alias="DeviceInformation"),
        pydantic.Field(alias="DeviceInformation", description="Detailed device information"),
    ] = None
    """
    Detailed device information
    """

    biometric_capabilities: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsBiometricCapabilities],
        FieldMetadata(alias="BiometricCapabilities"),
        pydantic.Field(alias="BiometricCapabilities", description="Device biometric capabilities"),
    ] = None
    """
    Device biometric capabilities
    """

    app_information: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAppInformation],
        FieldMetadata(alias="AppInformation"),
        pydantic.Field(alias="AppInformation", description="Mobile application specific information"),
    ] = None
    """
    Mobile application specific information
    """

    browser_information: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsBrowserInformation],
        FieldMetadata(alias="BrowserInformation"),
        pydantic.Field(alias="BrowserInformation", description="Browser-specific information"),
    ] = None
    """
    Browser-specific information
    """

    user_behavior: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsUserBehavior],
        FieldMetadata(alias="UserBehavior"),
        pydantic.Field(alias="UserBehavior", description="User behavior indicators"),
    ] = None
    """
    User behavior indicators
    """

    account_risk_indicators: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAccountRiskIndicators],
        FieldMetadata(alias="AccountRiskIndicators"),
        pydantic.Field(alias="AccountRiskIndicators", description="Risk indicators related to the account"),
    ] = None
    """
    Risk indicators related to the account
    """

    supplementary_data: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsSupplementaryData],
        FieldMetadata(alias="SupplementaryData"),
        pydantic.Field(
            alias="SupplementaryData",
            description="Additional information that cannot be captured in the structured fields and/or any other specific block\nThis may include information that is not available in the structured fields, such as a user's behavioural data\nlike their typing speed and typing patterns.",
        ),
    ] = None
    """
    Additional information that cannot be captured in the structured fields and/or any other specific block
    This may include information that is not available in the structured fields, such as a user's behavioural data
    like their typing speed and typing patterns.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
