

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_publication_revision_summary_validation_status import ProviderPublicationRevisionSummaryValidationStatus


class ProviderPublicationRevisionSummary(UniversalBaseModel):
    revision_hash: str
    service_id: str
    offer_id: str
    offer_hash: str
    binding_hash: str
    validation_status: ProviderPublicationRevisionSummaryValidationStatus
    created_at: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
