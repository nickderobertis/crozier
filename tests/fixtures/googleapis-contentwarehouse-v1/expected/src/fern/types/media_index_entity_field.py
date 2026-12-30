

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_index_entity_field_source import MediaIndexEntityFieldSource


class MediaIndexEntityField(UniversalBaseModel):
    """
    Packages entity id and score together for a given source.
    """

    custom_source: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customSource"),
        pydantic.Field(
            alias="customSource",
            description="The custom source should only be a-z[0-9] dashes, underscores, and colons. Special characters should be avoided.",
        ),
    ] = None
    """
    The custom source should only be a-z[0-9] dashes, underscores, and colons. Special characters should be avoided.
    """

    entity_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="entityId"), pydantic.Field(alias="entityId")
    ] = None
    quantized_score: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="quantizedScore"), pydantic.Field(alias="quantizedScore")
    ] = None
    source: typing.Optional[MediaIndexEntityFieldSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
