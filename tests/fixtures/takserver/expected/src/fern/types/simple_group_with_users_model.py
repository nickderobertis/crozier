

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SimpleGroupWithUsersModel(UniversalBaseModel):
    groupname: typing.Optional[str] = None
    users_in_group_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="usersInGroupList"),
        pydantic.Field(alias="usersInGroupList"),
    ] = None
    users_in_group_list_in: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="usersInGroupListIN"),
        pydantic.Field(alias="usersInGroupListIN"),
    ] = None
    users_in_group_list_out: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="usersInGroupListOUT"),
        pydantic.Field(alias="usersInGroupListOUT"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
