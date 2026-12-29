

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LocalsearchChainId(UniversalBaseModel):
    """
    An unique identification of a chain. The following are the possible chain id forms: 1) prominent_entity_id only: The entity uniquely represents a chain, which may have multiple sitechunks. 2) sitechunk only: The sitechunk uniquely represents a chain while the chain currently does not have an entity in KG. 3) prominent_entity_id + sitechunk: The chain could be represented by the entity, but not merged at last, and the sitechunks represents the chain better. 4) prominent_entity_id + category: There are multiple subchains for the prominent entity, and category is used to differentiate subchains. NOTE: the size and complexity of the ChainId proto has implications in the serving system and should be thoughtfully kept under control.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    The category associated with this chain, currently only used for subchains.
    """

    prominent_entity_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="prominentEntityId"),
        pydantic.Field(
            alias="prominentEntityId",
            description="The Knowledge Graph (KG) entity of the chain, found and used in chain mining.",
        ),
    ] = None
    """
    The Knowledge Graph (KG) entity of the chain, found and used in chain mining.
    """

    sitechunk: typing.Optional[str] = pydantic.Field(default=None)
    """
    The website sitechunk/domain that is owned by the chain.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
