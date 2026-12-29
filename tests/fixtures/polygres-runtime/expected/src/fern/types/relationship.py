

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .context_source_identity import ContextSourceIdentity
from .relationship_direction import RelationshipDirection


class Relationship(UniversalBaseModel):
    direction: RelationshipDirection
    from_: typing_extensions.Annotated[ContextSourceIdentity, FieldMetadata(alias="from"), pydantic.Field(alias="from")]
    to: ContextSourceIdentity
    type: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
