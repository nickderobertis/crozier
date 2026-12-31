

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publication_canary_result_payload_v1schema_version import PublicationCanaryResultPayloadV1SchemaVersion
from .publication_canary_result_payload_v1status import PublicationCanaryResultPayloadV1Status


class PublicationCanaryResultPayloadV1(UniversalBaseModel):
    schema_version: PublicationCanaryResultPayloadV1SchemaVersion
    provider_id: str
    revision_hash: str
    offer_hash: str
    challenge: str
    input_hash: str
    result_hash: str
    status: PublicationCanaryResultPayloadV1Status

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
