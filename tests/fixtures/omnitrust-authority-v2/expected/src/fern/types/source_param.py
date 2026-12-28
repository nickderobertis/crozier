

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SourceParam(UniversalBaseModel):
    """
    Dependency filter that scopes a value source by another attribute's value
    """

    attribute_uuid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attributeUuid"),
        pydantic.Field(
            alias="attributeUuid", description="UUID of the attribute whose value is used as a filter parameter"
        ),
    ] = None
    """
    UUID of the attribute whose value is used as a filter parameter
    """

    attribute_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="attributeName"),
        pydantic.Field(
            alias="attributeName",
            description="Name of the attribute; used as fallback when attributeUuid is not matched",
        ),
    ] = None
    """
    Name of the attribute; used as fallback when attributeUuid is not matched
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
