

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .post_topologies_by_id_discovery_policy_exclusions_response_exclusions_item import (
    PostTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem,
)


class PostTopologiesByIdDiscoveryPolicyExclusionsResponse(UniversalBaseModel):
    exclusions: typing.List[PostTopologiesByIdDiscoveryPolicyExclusionsResponseExclusionsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
