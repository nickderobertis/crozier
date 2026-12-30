

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_latent_entity_sources_item import RepositoryWebrefLatentEntitySourcesItem


class RepositoryWebrefLatentEntity(UniversalBaseModel):
    """
    Metadata about a latent entity and its relationship to a given child. See go/hits.
    """

    broader_importance: typing_extensions.Annotated[
        typing.Optional[typing.List[float]],
        FieldMetadata(alias="broaderImportance"),
        pydantic.Field(
            alias="broaderImportance",
            description="The relatedness score of the two entities corresponding to each source above.",
        ),
    ] = None
    """
    The relatedness score of the two entities corresponding to each source above.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The mid of the latent entity.
    """

    sources: typing.Optional[typing.List[RepositoryWebrefLatentEntitySourcesItem]] = pydantic.Field(default=None)
    """
    The sources this generalization relationship is coming from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
