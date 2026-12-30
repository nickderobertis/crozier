

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_mdvc_metadata_per_vertical_vertical_name import (
    RepositoryWebrefMdvcMetadataPerVerticalVerticalName,
)


class RepositoryWebrefMdvcMetadataPerVertical(UniversalBaseModel):
    """
    Per-vertical part. Next available tag: 19
    """

    compatible_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="compatibleIds"),
        pydantic.Field(
            alias="compatibleIds",
            description="Concept ids compatible with this topic: specializations and/or ones having this concept as a dimension. Always includes the topic itself.",
        ),
    ] = None
    """
    Concept ids compatible with this topic: specializations and/or ones having this concept as a dimension. Always includes the topic itself.
    """

    dimension_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="dimensionIds"),
        pydantic.Field(alias="dimensionIds", description="Concept ids of the dimension values of this topic."),
    ] = None
    """
    Concept ids of the dimension values of this topic.
    """

    expanded_output_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="expandedOutputIds"),
        pydantic.Field(
            alias="expandedOutputIds", description="Concept ids to annotate whenever this entity is annotated."
        ),
    ] = None
    """
    Concept ids to annotate whenever this entity is annotated.
    """

    generalization_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="generalizationIds"),
        pydantic.Field(alias="generalizationIds", description="Concept ids of the generalizations of this topic."),
    ] = None
    """
    Concept ids of the generalizations of this topic.
    """

    is_core: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isCore"),
        pydantic.Field(alias="isCore", description='True if the topic is considered a "core topic" for the vertical.'),
    ] = None
    """
    True if the topic is considered a "core topic" for the vertical.
    """

    is_dimension: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDimension"),
        pydantic.Field(
            alias="isDimension", description="If true, the entity is a dimension for some entities in the vertical."
        ),
    ] = None
    """
    If true, the entity is a dimension for some entities in the vertical.
    """

    is_generalization: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGeneralization"),
        pydantic.Field(
            alias="isGeneralization",
            description="If true, the entity is a generalization for some entities in the vertical.",
        ),
    ] = None
    """
    If true, the entity is a generalization for some entities in the vertical.
    """

    resolution_priority: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="resolutionPriority"),
        pydantic.Field(
            alias="resolutionPriority",
            description="Resolution priority for this entity. If there are many possible resolutions to a MDVC understanding, only the ones with the highest priority are annotated.",
        ),
    ] = None
    """
    Resolution priority for this entity. If there are many possible resolutions to a MDVC understanding, only the ones with the highest priority are annotated.
    """

    sub_vertical_fp: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="subVerticalFp"),
        pydantic.Field(
            alias="subVerticalFp", description="Fingerprints that identify the topic's sub-verticals, if any."
        ),
    ] = None
    """
    Fingerprints that identify the topic's sub-verticals, if any.
    """

    vertical_name: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMdvcMetadataPerVerticalVerticalName],
        FieldMetadata(alias="verticalName"),
        pydantic.Field(alias="verticalName", description="Name of the vertical this message is about."),
    ] = None
    """
    Name of the vertical this message is about.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
