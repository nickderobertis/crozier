

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudDocumentaiV1DocumentPageImageQualityScoresDetectedDefect(UniversalBaseModel):
    """
    Image Quality Defects
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence of detected defect. Range `[0, 1]` where `1` indicates strong confidence that the defect exists.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Name of the defect type. Supported values are: - `quality/defect_blurry` - `quality/defect_noisy` - `quality/defect_dark` - `quality/defect_faint` - `quality/defect_text_too_small` - `quality/defect_document_cutoff` - `quality/defect_text_cutoff` - `quality/defect_glare`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
