

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .copley_subreference_reference import CopleySubreferenceReference
from .copley_subreference_resolution import CopleySubreferenceResolution


class CopleySubreferenceMetadata(UniversalBaseModel):
    """
    Represents the most compound resolved entities and most nested unresolved references for a span. Useful for punting.
    """

    most_compound_resolved_entities: typing_extensions.Annotated[
        typing.Optional[typing.List[CopleySubreferenceResolution]],
        FieldMetadata(alias="mostCompoundResolvedEntities"),
        pydantic.Field(
            alias="mostCompoundResolvedEntities",
            description="Resolved entities are sorted from highest resolution score to lowest.",
        ),
    ] = None
    """
    Resolved entities are sorted from highest resolution score to lowest.
    """

    most_nested_unresolved_reference: typing_extensions.Annotated[
        typing.Optional[CopleySubreferenceReference],
        FieldMetadata(alias="mostNestedUnresolvedReference"),
        pydantic.Field(
            alias="mostNestedUnresolvedReference",
            description="This is a merged representation of the compound reference having the most_compound_resolved_entities as an argument.",
        ),
    ] = None
    """
    This is a merged representation of the compound reference having the most_compound_resolved_entities as an argument.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
