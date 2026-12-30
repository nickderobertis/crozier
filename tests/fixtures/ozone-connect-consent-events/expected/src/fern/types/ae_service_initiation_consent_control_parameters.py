

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_service_initiation_consent_schedule import AeServiceInitiationConsentSchedule


class AeServiceInitiationConsentControlParameters(UniversalBaseModel):
    """
    Control Parameters set the overall rules for the Payment Schedule
    """

    is_delegated_authentication: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsDelegatedAuthentication"),
        pydantic.Field(
            alias="IsDelegatedAuthentication",
            description="Indicates whether the all payment controls will be defined and managed by the TPP under the Payment with Delegated Authentication capability",
        ),
    ] = None
    """
    Indicates whether the all payment controls will be defined and managed by the TPP under the Payment with Delegated Authentication capability
    """

    consent_schedule: typing_extensions.Annotated[
        typing.Optional[AeServiceInitiationConsentSchedule],
        FieldMetadata(alias="ConsentSchedule"),
        pydantic.Field(alias="ConsentSchedule"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
