

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.attestation_bundle import AttestationBundle
from .open_confidential_session_response_profile import OpenConfidentialSessionResponseProfile
from .open_confidential_session_response_session import OpenConfidentialSessionResponseSession


class OpenConfidentialSessionResponse(UniversalBaseModel):
    profile: OpenConfidentialSessionResponseProfile
    session: OpenConfidentialSessionResponseSession
    attestation: AttestationBundle

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
