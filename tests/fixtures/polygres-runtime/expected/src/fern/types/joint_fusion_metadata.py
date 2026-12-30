

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .joint_fusion_metadata_method import JointFusionMetadataMethod
from .joint_fusion_weights import JointFusionWeights


class JointFusionMetadata(UniversalBaseModel):
    k: int
    method: JointFusionMetadataMethod
    weights: JointFusionWeights

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
