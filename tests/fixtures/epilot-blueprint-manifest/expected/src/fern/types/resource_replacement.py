

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ResourceReplacement(UniversalBaseModel):
    original_address: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="originalAddress"),
        pydantic.Field(alias="originalAddress", description="Original resource ID to be replaced"),
    ]
    """
    Original resource ID to be replaced
    """

    replacement_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="replacementId"),
        pydantic.Field(alias="replacementId", description="ID of the resource that will replace the original"),
    ]
    """
    ID of the resource that will replace the original
    """

    replacement_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="replacementName"),
        pydantic.Field(alias="replacementName", description="Name of the resource that will replace the original"),
    ] = None
    """
    Name of the resource that will replace the original
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
