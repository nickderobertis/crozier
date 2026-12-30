

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_link_kind_flags import RepositoryWebrefLinkKindFlags


class RepositoryWebrefLinkKindInfo(UniversalBaseModel):
    """
    Information about one of the types of a linked entity.
    """

    flags: typing.Optional[RepositoryWebrefLinkKindFlags] = pydantic.Field(default=None)
    """
    The flags associated with the link kind.
    """

    topic_property_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="topicPropertyName"),
        pydantic.Field(
            alias="topicPropertyName",
            description='If the link was extracted from a property, the name of the property. Can start with an exclamation mark "!" to indicate that the inverse relationship is specified. (e.g. "!/tv/tv_series_episode/series" is the inverse of "tv/tv_program/episodes").',
        ),
    ] = None
    """
    If the link was extracted from a property, the name of the property. Can start with an exclamation mark "!" to indicate that the inverse relationship is specified. (e.g. "!/tv/tv_series_episode/series" is the inverse of "tv/tv_program/episodes").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
