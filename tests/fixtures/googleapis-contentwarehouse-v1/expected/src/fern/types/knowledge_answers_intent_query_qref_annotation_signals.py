

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryQrefAnnotationSignals(UniversalBaseModel):
    """
    Signals associated with Qref annotations.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Numeric value associated with each annotation within the Qref servlet output.
    """

    trusted_name_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="trustedNameConfidence"),
        pydantic.Field(
            alias="trustedNameConfidence",
            description="Trusted name confidence signal https://g3doc.corp.google.com/repository/webref/preprocessing/names/tnc_classifier/README.md",
        ),
    ] = None
    """
    Trusted name confidence signal https://g3doc.corp.google.com/repository/webref/preprocessing/names/tnc_classifier/README.md
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
