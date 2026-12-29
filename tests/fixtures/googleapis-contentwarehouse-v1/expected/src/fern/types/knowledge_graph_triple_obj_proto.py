

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KnowledgeGraphTripleObjProto(UniversalBaseModel):
    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    The encoded proto data.
    """

    descriptor_full_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="descriptorFullName"),
        pydantic.Field(
            alias="descriptorFullName",
            description="The full name of the proto descriptor, such as 'music.AlbumSummary'.",
        ),
    ] = None
    """
    The full name of the proto descriptor, such as 'music.AlbumSummary'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
