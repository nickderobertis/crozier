

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_latent_entity import RepositoryWebrefLatentEntity


class RepositoryWebrefLatentEntities(UniversalBaseModel):
    """
    A list of entities that are latent given this entity. For example, "Lionel Messi" can have the latent entity "FC Barcelona". See go/refx-latent-entities for detailed description.
    """

    latent_entity: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefLatentEntity]],
        FieldMetadata(alias="latentEntity"),
        pydantic.Field(
            alias="latentEntity",
            description='Latent entities with associated metadata including source of the relationship. This is pruned ("compacted") from the concept table and will never reach the annotator.',
        ),
    ] = None
    """
    Latent entities with associated metadata including source of the relationship. This is pruned ("compacted") from the concept table and will never reach the annotator.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
