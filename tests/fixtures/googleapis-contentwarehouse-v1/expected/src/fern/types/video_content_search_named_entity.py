

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoContentSearchNamedEntity(UniversalBaseModel):
    """
    Message for SAFT named entities.
    """

    entity_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityType"),
        pydantic.Field(alias="entityType", description="Type name: e.g. /saft/person for a person's name."),
    ] = None
    """
    Type name: e.g. /saft/person for a person's name.
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Text referring to an entity of type entity_type;
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
