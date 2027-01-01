

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .feature_health_event_reason_text_block import FeatureHealthEventReasonTextBlock
from .feature_health_event_reason_url_block import FeatureHealthEventReasonUrlBlock


class FeatureHealthEventReason(UniversalBaseModel):
    text_blocks: typing.List[FeatureHealthEventReasonTextBlock]
    url_blocks: typing.List[FeatureHealthEventReasonUrlBlock]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
