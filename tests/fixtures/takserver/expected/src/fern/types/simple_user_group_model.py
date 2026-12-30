

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SimpleUserGroupModel(UniversalBaseModel):
    username: typing.Optional[str] = None
    group_list: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="groupList"), pydantic.Field(alias="groupList")
    ] = None
    group_list_in: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="groupListIN"), pydantic.Field(alias="groupListIN")
    ] = None
    group_list_out: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="groupListOUT"), pydantic.Field(alias="groupListOUT")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
