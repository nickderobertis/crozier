

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_intent_query_custom_vehicle_action_argument_annotator_signals import (
    KnowledgeAnswersIntentQueryCustomVehicleActionArgumentAnnotatorSignals,
)
from .knowledge_answers_intent_query_freetext_annotation_signals import (
    KnowledgeAnswersIntentQueryFreetextAnnotationSignals,
)
from .knowledge_answers_intent_query_nimble_annotation_signals import KnowledgeAnswersIntentQueryNimbleAnnotationSignals
from .knowledge_answers_intent_query_ntpr_annotation_signals import KnowledgeAnswersIntentQueryNtprAnnotationSignals
from .knowledge_answers_intent_query_qref_annotation_signals import KnowledgeAnswersIntentQueryQrefAnnotationSignals
from .knowledge_answers_intent_query_semantic_annotation_signals import (
    KnowledgeAnswersIntentQuerySemanticAnnotationSignals,
)
from .knowledge_answers_intent_query_teleport_argument_annotator_signals import (
    KnowledgeAnswersIntentQueryTeleportArgumentAnnotatorSignals,
)


class KnowledgeAnswersIntentQueryAnnotationLayerSignals(UniversalBaseModel):
    """
    Signals coming from the Annotation Layer of TUIG. See more details at http://go/unified-intent-generation-apis.
    """

    custom_vehicle_action_argument_annotator_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryCustomVehicleActionArgumentAnnotatorSignals],
        FieldMetadata(alias="customVehicleActionArgumentAnnotatorSignals"),
        pydantic.Field(alias="customVehicleActionArgumentAnnotatorSignals"),
    ] = None
    freetext_annotation_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryFreetextAnnotationSignals],
        FieldMetadata(alias="freetextAnnotationSignals"),
        pydantic.Field(alias="freetextAnnotationSignals"),
    ] = None
    nimble_annotation_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryNimbleAnnotationSignals],
        FieldMetadata(alias="nimbleAnnotationSignals"),
        pydantic.Field(alias="nimbleAnnotationSignals"),
    ] = None
    ntpr_annotation_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryNtprAnnotationSignals],
        FieldMetadata(alias="ntprAnnotationSignals"),
        pydantic.Field(alias="ntprAnnotationSignals"),
    ] = None
    qref_annotation_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryQrefAnnotationSignals],
        FieldMetadata(alias="qrefAnnotationSignals"),
        pydantic.Field(alias="qrefAnnotationSignals"),
    ] = None
    semantic_annotation_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQuerySemanticAnnotationSignals],
        FieldMetadata(alias="semanticAnnotationSignals"),
        pydantic.Field(alias="semanticAnnotationSignals"),
    ] = None
    teleport_argument_annotator_signals: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersIntentQueryTeleportArgumentAnnotatorSignals],
        FieldMetadata(alias="teleportArgumentAnnotatorSignals"),
        pydantic.Field(alias="teleportArgumentAnnotatorSignals"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
