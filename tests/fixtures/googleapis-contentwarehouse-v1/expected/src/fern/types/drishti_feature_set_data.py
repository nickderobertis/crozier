

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drishti_feature_extra import DrishtiFeatureExtra
from .drishti_feature_set_data_feature_set_element import DrishtiFeatureSetDataFeatureSetElement
from .drishti_label_set_element import DrishtiLabelSetElement


class DrishtiFeatureSetData(UniversalBaseModel):
    extra: typing.Optional[typing.List[DrishtiFeatureExtra]] = pydantic.Field(default=None)
    """
    Extra information for this particular FeatureSetData (example timestamp of this frame in the video). (Almost never used).
    """

    feature: typing.Optional[typing.List[DrishtiFeatureSetDataFeatureSetElement]] = pydantic.Field(default=None)
    """
    The following can have multiple FeatureSetElement(s) Each of these FeatureSetElement correspond to the various feature groups. One concrete example is the way these features are generated - example audio, video or OCR.
    """

    label: typing.Optional[typing.List[DrishtiLabelSetElement]] = pydantic.Field(default=None)
    """
    Labels for this particular FeatureSetData. (Almost never used). Only interesting when you have (for example) frame level labels.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
