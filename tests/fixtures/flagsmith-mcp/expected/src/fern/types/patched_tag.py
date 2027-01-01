

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tag_type_enum import TagTypeEnum


class PatchedTag(UniversalBaseModel):
    id: typing.Optional[int] = None
    label: typing.Optional[str] = None
    color: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hexadecimal value of the tag color
    """

    description: typing.Optional[str] = None
    project: typing.Optional[int] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    is_permanent: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When applied to a feature, it means this feature should be excluded from stale flags logic.
    """

    is_system_tag: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates that a tag was created by the system, not the user.
    """

    type: typing.Optional[TagTypeEnum] = pydantic.Field(default=None)
    """
    Field used to provide a consistent identifier for the FE and API to use for business logic.
    
    * `NONE` - None
    * `STALE` - Stale
    * `GITHUB` - Github
    * `UNHEALTHY` - Unhealthy
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
