

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .concepts_concept_id import ConceptsConceptId


class KnowledgeAnswersIntentQueryConceptInfo(UniversalBaseModel):
    """
    Concept provides meaning semantics captured in a continuous space, as opposed to MRF. go/concepts-roofshot.
    """

    id: typing.Optional[ConceptsConceptId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
