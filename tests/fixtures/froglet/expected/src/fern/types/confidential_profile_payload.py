

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ConfidentialProfilePayload(UniversalBaseModel):
    """
    TEE service profile. Describes the attestation platform, measurement, and encryption parameters for a confidential execution environment.
    """

    provider_id: str
    profile_id: str
    service_class: str
    allowed_workload_kind: str
    execution_mode: str
    attestation_platform: str
    measurement: str = pydantic.Field()
    """
    Hex-encoded platform measurement (PCR values or equivalent).
    """

    key_release_policy_hash: str
    input_encryption_algorithm: str
    output_encryption_algorithm: str
    service_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    output_schema: typing.Optional[typing.Dict[str, typing.Any]] = None
    max_input_bytes: int
    max_runtime_ms: int
    max_output_bytes: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
