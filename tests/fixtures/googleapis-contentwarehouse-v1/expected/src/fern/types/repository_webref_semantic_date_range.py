

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefSemanticDateRange(UniversalBaseModel):
    """
    A date range for an entity. E.g. lifespan of a person, release date of a movie, ...
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Indicates how confident we are this extracted range is relevant to a document (document to be infered from context).
    """

    end: typing.Optional[str] = pydantic.Field(default=None)
    """
    End date extracted from the entity along end_source_property.
    """

    end_source_property: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="endSourceProperty"),
        pydantic.Field(alias="endSourceProperty", description="KG-property that links the entity to the end date."),
    ] = None
    """
    KG-property that links the entity to the end date.
    """

    source_entity_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceEntityMid"),
        pydantic.Field(alias="sourceEntityMid", description="Entity from which this range was extracted."),
    ] = None
    """
    Entity from which this range was extracted.
    """

    start: typing.Optional[str] = pydantic.Field(default=None)
    """
    Start date extracted from the entity along start_source_property.
    """

    start_source_property: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="startSourceProperty"),
        pydantic.Field(alias="startSourceProperty", description="KG-property that links the entity to the start date."),
    ] = None
    """
    KG-property that links the entity to the start date.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
