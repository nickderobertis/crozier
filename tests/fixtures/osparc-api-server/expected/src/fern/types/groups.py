

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .users_group import UsersGroup


class Groups(UniversalBaseModel):
    me: UsersGroup
    organizations: typing.Optional[typing.List[UsersGroup]] = None
    all_: typing_extensions.Annotated[UsersGroup, FieldMetadata(alias="all"), pydantic.Field(alias="all")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
