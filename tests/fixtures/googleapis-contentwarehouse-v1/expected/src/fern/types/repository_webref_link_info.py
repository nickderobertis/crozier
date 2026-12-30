

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_entity_link_metadata import RepositoryWebrefEntityLinkMetadata
from .repository_webref_entity_link_source import RepositoryWebrefEntityLinkSource


class RepositoryWebrefLinkInfo(UniversalBaseModel):
    """
    Represents all information we have about a specific/localized link. Next available tag: 11.
    """

    aggregated_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="aggregatedScore"),
        pydantic.Field(alias="aggregatedScore", description="The score aggregated from all sources."),
    ] = None
    """
    The score aggregated from all sources.
    """

    is_preferred_direction: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPreferredDirection"),
        pydantic.Field(
            alias="isPreferredDirection",
            description="The EntityJoin keeps bi-directional links, but for some applications we only need them in one direction. This value indicates whether this is the preferred direction to keep. (We usually prefer keeping the link from the less common to the more common entity for performance reasons). For categorical links the preferred direction is from child to parent.",
        ),
    ] = None
    """
    The EntityJoin keeps bi-directional links, but for some applications we only need them in one direction. This value indicates whether this is the preferred direction to keep. (We usually prefer keeping the link from the less common to the more common entity for performance reasons). For categorical links the preferred direction is from child to parent.
    """

    metadata: typing.Optional[RepositoryWebrefEntityLinkMetadata] = pydantic.Field(default=None)
    """
    The metadata associated with the link.
    """

    source: typing.Optional[typing.List[RepositoryWebrefEntityLinkSource]] = pydantic.Field(default=None)
    """
    The per-source scores.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
