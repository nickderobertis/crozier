

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingQRefAnnotationEntityRelationship(UniversalBaseModel):
    entity_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="entityIndex"),
        pydantic.Field(alias="entityIndex", description="The index of the other entity in the relationship."),
    ] = None
    """
    The index of the other entity in the relationship.
    """

    implied_by: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="impliedBy"),
        pydantic.Field(
            alias="impliedBy", description="True if this entity is implied by the other (includes geo contains)."
        ),
    ] = None
    """
    True if this entity is implied by the other (includes geo contains).
    """

    implies: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if this entity implies the other (includes geo contained by).
    """

    link_property_name: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="linkPropertyName"),
        pydantic.Field(alias="linkPropertyName", description="Names of the relationship links."),
    ] = None
    """
    Names of the relationship links.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
