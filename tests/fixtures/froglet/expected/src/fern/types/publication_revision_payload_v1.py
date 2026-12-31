

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .local_verification_evidence import LocalVerificationEvidence
from .publication_build_evidence_v1 import PublicationBuildEvidenceV1
from .publication_revision_payload_v1schema_version import PublicationRevisionPayloadV1SchemaVersion
from .publication_revision_price import PublicationRevisionPrice
from .publication_revision_service_v1 import PublicationRevisionServiceV1
from .resolved_publication_limits import ResolvedPublicationLimits


class PublicationRevisionPayloadV1(UniversalBaseModel):
    schema_version: PublicationRevisionPayloadV1SchemaVersion
    provider_id: str
    service_id: str
    offer_id: str
    offer_hash: str
    binding_hash: str
    package_digest: str
    runtime: str
    package_kind: str
    build_evidence: typing.Optional[PublicationBuildEvidenceV1] = None
    service: PublicationRevisionServiceV1
    limits: ResolvedPublicationLimits
    price: PublicationRevisionPrice
    local_verification: LocalVerificationEvidence

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
