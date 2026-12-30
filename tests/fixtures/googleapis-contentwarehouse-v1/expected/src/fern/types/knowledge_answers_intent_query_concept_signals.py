

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryConceptSignals(UniversalBaseModel):
    """
    Signal data for associated Concepts (go/concept-roofshot).
    """

    data_epoch_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dataEpochId"),
        pydantic.Field(alias="dataEpochId", description="Concepts data epoch used to annotate the queries."),
    ] = None
    """
    Concepts data epoch used to annotate the queries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
