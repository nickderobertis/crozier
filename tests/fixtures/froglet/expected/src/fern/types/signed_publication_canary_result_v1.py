

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_canary_result_payload_v1 import PublicationCanaryResultPayloadV1


class SignedPublicationCanaryResultV1(UniversalBaseModel):
    payload_hash: str
    signer_pubkey: str
    signature: str
    payload: PublicationCanaryResultPayloadV1

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
