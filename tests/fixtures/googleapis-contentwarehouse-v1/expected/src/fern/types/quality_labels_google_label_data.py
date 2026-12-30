

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_labels_google_label_data_label import QualityLabelsGoogleLabelDataLabel


class QualityLabelsGoogleLabelData(UniversalBaseModel):
    label: typing.Optional[typing.List[QualityLabelsGoogleLabelDataLabel]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
