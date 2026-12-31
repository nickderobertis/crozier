

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AttestationBundle(UniversalBaseModel):
    """
    Raw TEE attestation evidence bundle. Passed alongside the session artifact so requesters can independently verify the TEE measurement.
    """

    schema_version: str
    platform: str
    backend: str
    measurement: str
    session_public_key: str
    key_release_policy_hash: str
    issued_at: int
    expires_at: int
    claims: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Platform-specific attestation claims (JSON).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
