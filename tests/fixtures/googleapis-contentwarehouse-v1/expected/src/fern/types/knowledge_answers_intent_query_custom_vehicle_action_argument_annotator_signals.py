

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryCustomVehicleActionArgumentAnnotatorSignals(UniversalBaseModel):
    """
    Signals associated with CustomVehicleActionArgumentAnnotator annotations.
    """

    additional_annotation_data: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="additionalAnnotationData"),
        pydantic.Field(
            alias="additionalAnnotationData",
            description="Stores any additional data which is required only at the intent fulfilment phase.",
        ),
    ] = None
    """
    Stores any additional data which is required only at the intent fulfilment phase.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
