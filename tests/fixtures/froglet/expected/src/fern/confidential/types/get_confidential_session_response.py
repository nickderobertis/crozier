

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.attestation_bundle import AttestationBundle
from .get_confidential_session_response_profile import GetConfidentialSessionResponseProfile
from .get_confidential_session_response_session import GetConfidentialSessionResponseSession


class GetConfidentialSessionResponse(UniversalBaseModel):
    profile: GetConfidentialSessionResponseProfile
    session: GetConfidentialSessionResponseSession
    attestation: AttestationBundle

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
