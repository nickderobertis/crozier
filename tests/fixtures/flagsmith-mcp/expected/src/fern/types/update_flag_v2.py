

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .environment_default import EnvironmentDefault
from .feature_identifier import FeatureIdentifier
from .segment_override import SegmentOverride


class UpdateFlagV2(UniversalBaseModel):
    feature: FeatureIdentifier
    environment_default: EnvironmentDefault
    segment_overrides: typing.Optional[typing.List[SegmentOverride]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
