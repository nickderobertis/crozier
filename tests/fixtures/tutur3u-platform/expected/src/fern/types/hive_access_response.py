

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HiveAccessResponse(UniversalBaseModel):
    has_access: typing_extensions.Annotated[bool, FieldMetadata(alias="hasAccess"), pydantic.Field(alias="hasAccess")]
    is_admin: typing_extensions.Annotated[bool, FieldMetadata(alias="isAdmin"), pydantic.Field(alias="isAdmin")]
    is_member: typing_extensions.Annotated[bool, FieldMetadata(alias="isMember"), pydantic.Field(alias="isMember")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
