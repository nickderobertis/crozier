

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .base_edge_identity_feature_state import BaseEdgeIdentityFeatureState


class GetEdgeIdentityOverridesResult(UniversalBaseModel):
    identifier: str
    identity_uuid: str
    feature_state: BaseEdgeIdentityFeatureState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
