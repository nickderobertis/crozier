

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .local_verification_evidence import LocalVerificationEvidence
from .provider_control_evidence_lifecycle_status import ProviderControlEvidenceLifecycleStatus
from .signed_publication_revision_v1 import SignedPublicationRevisionV1


class ProviderControlEvidence(UniversalBaseModel):
    provider_id: str
    descriptor_hash: str
    offer_hash: str
    offer_id: str
    lifecycle_status: ProviderControlEvidenceLifecycleStatus = pydantic.Field()
    """
    Local immutable-revision lifecycle state after publication. `legacy_unverified` is returned only for compatibility offers that have no lifecycle-eligible verified revision.
    """

    service_id: typing.Optional[str] = None
    local_verification: typing.Optional[LocalVerificationEvidence] = None
    publication_revision: typing.Optional[SignedPublicationRevisionV1] = None
    activation_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Opaque identifier for the exact active lifecycle instance created by this verified publish. Present for lifecycle-eligible publishes and omitted for legacy unverified compatibility offers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
