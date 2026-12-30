

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_biometric_capabilities_biometric_types_item import (
    AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem,
)


class AeDebtorIndicatorsBiometricCapabilities(UniversalBaseModel):
    """
    Device biometric capabilities
    """

    supports_biometric: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="SupportsBiometric"),
        pydantic.Field(alias="SupportsBiometric", description="Whether device supports biometric authentication"),
    ] = None
    """
    Whether device supports biometric authentication
    """

    biometric_types: typing_extensions.Annotated[
        typing.Optional[typing.List[AeDebtorIndicatorsBiometricCapabilitiesBiometricTypesItem]],
        FieldMetadata(alias="BiometricTypes"),
        pydantic.Field(alias="BiometricTypes", description="Types of biometric authentication supported"),
    ] = None
    """
    Types of biometric authentication supported
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
