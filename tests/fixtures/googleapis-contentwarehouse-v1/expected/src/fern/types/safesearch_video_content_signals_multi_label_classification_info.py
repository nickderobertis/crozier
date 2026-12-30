

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .safesearch_video_content_signals_multi_label_output import SafesearchVideoContentSignalsMultiLabelOutput


class SafesearchVideoContentSignalsMultiLabelClassificationInfo(UniversalBaseModel):
    """
    Information about multi-label classification result (the scores and whether frame features were used).
    """

    frame_features_present: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="frameFeaturesPresent"), pydantic.Field(alias="frameFeaturesPresent")
    ] = None
    output: typing.Optional[SafesearchVideoContentSignalsMultiLabelOutput] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
