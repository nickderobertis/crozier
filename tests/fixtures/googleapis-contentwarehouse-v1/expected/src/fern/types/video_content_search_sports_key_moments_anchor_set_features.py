

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchSportsKeyMomentsAnchorSetFeatures(UniversalBaseModel):
    """
    Features for a set of Sports Key Moments (SKM) Anchors. Each instance of this object should be associated with a VideoAnchorSets object. Next ID: 3
    """

    prefilter_classification_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="prefilterClassificationLabel"),
        pydantic.Field(
            alias="prefilterClassificationLabel",
            description='The Prefilter classification label associated with the video that contains the VideoAnchorSets this object is asociated with. E.g. "basketball".',
        ),
    ] = None
    """
    The Prefilter classification label associated with the video that contains the VideoAnchorSets this object is asociated with. E.g. "basketball".
    """

    tensorflow_model_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tensorflowModelVersion"),
        pydantic.Field(alias="tensorflowModelVersion", description="Version of the underlying TensorFlow model."),
    ] = None
    """
    Version of the underlying TensorFlow model.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
