

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_debtor_indicators_authentication_authentication_channel import (
    AeDebtorIndicatorsAuthenticationAuthenticationChannel,
)
from .ae_debtor_indicators_authentication_authentication_flow import AeDebtorIndicatorsAuthenticationAuthenticationFlow
from .ae_debtor_indicators_authentication_challenge_outcome import AeDebtorIndicatorsAuthenticationChallengeOutcome
from .ae_debtor_indicators_authentication_inherence_factor import AeDebtorIndicatorsAuthenticationInherenceFactor
from .ae_debtor_indicators_authentication_knowledge_factor import AeDebtorIndicatorsAuthenticationKnowledgeFactor
from .ae_debtor_indicators_authentication_possession_factor import AeDebtorIndicatorsAuthenticationPossessionFactor


class AeDebtorIndicatorsAuthentication(UniversalBaseModel):
    """
    The authentication method used by the User to access their account with the TPP
    """

    authentication_channel: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthenticationAuthenticationChannel],
        FieldMetadata(alias="AuthenticationChannel"),
        pydantic.Field(alias="AuthenticationChannel", description="Channel on which the User was authenticated"),
    ] = None
    """
    Channel on which the User was authenticated
    """

    possession_factor: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthenticationPossessionFactor],
        FieldMetadata(alias="PossessionFactor"),
        pydantic.Field(alias="PossessionFactor", description="The User's possession, that only the User possesses"),
    ] = None
    """
    The User's possession, that only the User possesses
    """

    knowledge_factor: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthenticationKnowledgeFactor],
        FieldMetadata(alias="KnowledgeFactor"),
        pydantic.Field(alias="KnowledgeFactor", description="The User's knowledge, that only the User knows"),
    ] = None
    """
    The User's knowledge, that only the User knows
    """

    inherence_factor: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthenticationInherenceFactor],
        FieldMetadata(alias="InherenceFactor"),
        pydantic.Field(
            alias="InherenceFactor",
            description="The User's inherance, that is unique to the User's physical characteristics",
        ),
    ] = None
    """
    The User's inherance, that is unique to the User's physical characteristics
    """

    challenge_outcome: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthenticationChallengeOutcome],
        FieldMetadata(alias="ChallengeOutcome"),
        pydantic.Field(
            alias="ChallengeOutcome",
            description="The result of multi-factor authentication performed by the TPP, with NotPerformed indication the User was not required to authenticate before consenting to the requested payment",
        ),
    ] = None
    """
    The result of multi-factor authentication performed by the TPP, with NotPerformed indication the User was not required to authenticate before consenting to the requested payment
    """

    authentication_flow: typing_extensions.Annotated[
        typing.Optional[AeDebtorIndicatorsAuthenticationAuthenticationFlow],
        FieldMetadata(alias="AuthenticationFlow"),
        pydantic.Field(alias="AuthenticationFlow"),
    ] = None
    authentication_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AuthenticationValue"),
        pydantic.Field(
            alias="AuthenticationValue",
            description="Cryptographic proof of authentication where supported by the device and protocol.",
        ),
    ] = None
    """
    Cryptographic proof of authentication where supported by the device and protocol.
    """

    challenge_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="ChallengeDateTime"),
        pydantic.Field(alias="ChallengeDateTime"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
