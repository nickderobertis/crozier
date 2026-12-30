

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drishti_feature_extra import DrishtiFeatureExtra
from .drishti_feature_set_data import DrishtiFeatureSetData
from .drishti_label_set_element import DrishtiLabelSetElement


class DrishtiFeatureSetDataSequence(UniversalBaseModel):
    """
    This represents a sequence (ordered) of FeatureSetData elements.
    """

    element: typing.Optional[typing.List[DrishtiFeatureSetData]] = pydantic.Field(default=None)
    """
    FeatureSetData contains the features. In most scenarios, you only have one element. However, multiple elements are appropriate in case of videos where each element may correspond to a frame in the video.
    """

    extra: typing.Optional[typing.List[DrishtiFeatureExtra]] = pydantic.Field(default=None)
    """
    Some extra information about this FeatureSetDataSequence. (Almost never used).
    """

    label: typing.Optional[typing.List[DrishtiLabelSetElement]] = pydantic.Field(default=None)
    """
    Global (video-level) labels. In most cases, you only have one LabelSetElement. All the labels will be stored in this single LabelSetElement. Scenarios where you may have multiple LabelSetElement(s) is (for example) when you want to differentiate the labels into various sub-groups - eg, central vs relevant, kg-ids vs queries, etc.
    """

    timestamp: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    If set, must be same length as element. Each entry is the timestamp in microseconds where the FeatureSetData element was extracted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
