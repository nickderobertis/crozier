

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .discovery_candidate_classification import DiscoveryCandidateClassification
from .discovery_column import DiscoveryColumn
from .discovery_reason import DiscoveryReason
from .discovery_source import DiscoverySource
from .discovery_vector import DiscoveryVector


class DiscoveryCandidate(UniversalBaseModel):
    classification: DiscoveryCandidateClassification
    columns: typing.Optional[typing.List[DiscoveryColumn]] = None
    reasons: typing.List[DiscoveryReason]
    source: DiscoverySource
    vectors: typing.List[DiscoveryVector]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
