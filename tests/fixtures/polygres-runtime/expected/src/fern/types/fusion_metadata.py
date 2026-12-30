

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .fusion_metadata_method import FusionMetadataMethod


class FusionMetadata(UniversalBaseModel):
    context_weight: float
    graph_weight: float
    k: int
    method: FusionMetadataMethod

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
