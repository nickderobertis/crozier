

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_identifier import FeatureIdentifier
from .feature_update_segment_data import FeatureUpdateSegmentData
from .feature_value import FeatureValue


class UpdateFlag(UniversalBaseModel):
    feature: FeatureIdentifier
    segment: typing.Optional[FeatureUpdateSegmentData] = None
    enabled: bool
    value: FeatureValue

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
