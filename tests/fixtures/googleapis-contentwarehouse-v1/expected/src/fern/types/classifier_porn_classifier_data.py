

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .classifier_porn_classifier_data_classification import ClassifierPornClassifierDataClassification


class ClassifierPornClassifierData(UniversalBaseModel):
    """
    Next ID: 6
    """

    classification: typing.Optional[typing.List[ClassifierPornClassifierDataClassification]] = None
    image_based_detection_done: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="imageBasedDetectionDone"),
        pydantic.Field(
            alias="imageBasedDetectionDone",
            description="Records whether the image linker is run already. This is only used for Alexandria but NOT for Segindexer.",
        ),
    ] = None
    """
    Records whether the image linker is run already. This is only used for Alexandria but NOT for Segindexer.
    """

    timestamp: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
