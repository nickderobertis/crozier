

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_saft_identifier import NlpSaftIdentifier


class NlpSaftEntityProfileRelated(UniversalBaseModel):
    """
    Related entities.
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of occurrences.
    """

    inverse: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Inverse relations can be marked in a bidirectional graph.
    """

    relation_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="relationId"),
        pydantic.Field(alias="relationId", description="Optional integer id for the relation."),
    ] = None
    """
    Optional integer id for the relation.
    """

    relation_identifier: typing_extensions.Annotated[
        typing.Optional[NlpSaftIdentifier],
        FieldMetadata(alias="relationIdentifier"),
        pydantic.Field(alias="relationIdentifier", description="Optional external identifier for the relation."),
    ] = None
    """
    Optional external identifier for the relation.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Score for related entity, i.e. p(e->r | e).
    """

    target_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetId"),
        pydantic.Field(alias="targetId", description="Profile id of related entity."),
    ] = None
    """
    Profile id of related entity.
    """

    target_identifier: typing_extensions.Annotated[
        typing.Optional[NlpSaftIdentifier],
        FieldMetadata(alias="targetIdentifier"),
        pydantic.Field(alias="targetIdentifier", description="Optional external identifier for the target entity."),
    ] = None
    """
    Optional external identifier for the target entity.
    """

    target_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="targetName"),
        pydantic.Field(alias="targetName", description="Name of related entity."),
    ] = None
    """
    Name of related entity.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of relation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
