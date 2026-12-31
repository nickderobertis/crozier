

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_identifier import FeatureIdentifier
from .segment_identifier import SegmentIdentifier


class DeleteSegmentOverride(UniversalBaseModel):
    feature: FeatureIdentifier
    segment: SegmentIdentifier

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
