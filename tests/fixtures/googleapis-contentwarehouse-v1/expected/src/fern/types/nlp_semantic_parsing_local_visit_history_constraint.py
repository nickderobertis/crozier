

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_local_visit_history_constraint_visited_type import (
    NlpSemanticParsingLocalVisitHistoryConstraintVisitedType,
)


class NlpSemanticParsingLocalVisitHistoryConstraint(UniversalBaseModel):
    """
    Constraint for visited, as in if a location has been visited before.
    """

    visited_type: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingLocalVisitHistoryConstraintVisitedType],
        FieldMetadata(alias="visitedType"),
        pydantic.Field(alias="visitedType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
