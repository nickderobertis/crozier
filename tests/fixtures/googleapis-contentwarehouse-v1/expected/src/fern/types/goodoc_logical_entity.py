

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_logical_entity_link import GoodocLogicalEntityLink


class GoodocLogicalEntity(UniversalBaseModel):
    """
    A logical entity in the abstract is just a group of links to the goodoc. Depending on the kind of item, a separate proto file should extend this to define the logical structure for that kind. For example. newspapers.proto defines the logical entity for newspapers. LogicalEntity is also used within some SemanticLabels, for example, for a table-of-contents link.
    """

    metadata: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Metadata"), pydantic.Field(alias="Metadata")
    ] = None
    link: typing.Optional[typing.List[GoodocLogicalEntityLink]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
