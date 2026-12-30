

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeAnswersIntentQueryPersonalEntityEntityRelationship(UniversalBaseModel):
    """
    The relationship information from QRef. Only included if the QRefAnnotator is initialised with include_annotated_relationships.
    """

    entity_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="entityIndex"),
        pydantic.Field(alias="entityIndex", description="The index of the other entity in the relationship."),
    ] = None
    """
    The index of the other entity in the relationship.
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
