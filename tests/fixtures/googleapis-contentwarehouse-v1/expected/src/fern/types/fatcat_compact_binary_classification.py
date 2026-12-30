

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fatcat_compact_binary_classification_binary_classifier import FatcatCompactBinaryClassificationBinaryClassifier


class FatcatCompactBinaryClassification(UniversalBaseModel):
    binary_classifier: typing_extensions.Annotated[
        typing.Optional[FatcatCompactBinaryClassificationBinaryClassifier],
        FieldMetadata(alias="binaryClassifier"),
        pydantic.Field(
            alias="binaryClassifier",
            description="Either binary_classifier will be set, using the enum above, or binary_classifier_name will be set, if it is not one of the classifiers in the enum - never both.",
        ),
    ] = None
    """
    Either binary_classifier will be set, using the enum above, or binary_classifier_name will be set, if it is not one of the classifiers in the enum - never both.
    """

    binary_classifier_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="binaryClassifierName"), pydantic.Field(alias="binaryClassifierName")
    ] = None
    discrete_fraction: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="discreteFraction"),
        pydantic.Field(
            alias="discreteFraction",
            description="A CompactDocClassification will not usually have a weight. For a CompactSiteClassification, this value will be 0...127 corresponding to 0.0...1.0, indicating fraction of the site that this label applies to",
        ),
    ] = None
    """
    A CompactDocClassification will not usually have a weight. For a CompactSiteClassification, this value will be 0...127 corresponding to 0.0...1.0, indicating fraction of the site that this label applies to
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
