

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_control_evidence import ProviderControlEvidence
from .provider_control_mutation_response_artifacts_item import ProviderControlMutationResponseArtifactsItem
from .provider_control_offer_record import ProviderControlOfferRecord


class ProviderControlMutationResponse(UniversalBaseModel):
    request_id: str
    status: str
    failure_kind: typing.Optional[str] = None
    summary: str
    artifacts: typing.List[ProviderControlMutationResponseArtifactsItem]
    evidence: ProviderControlEvidence
    offer: ProviderControlOfferRecord

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
