

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class User(UniversalBaseModel):
    email: str
    password: str
    company_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="companyId"), pydantic.Field(alias="companyId")
    ] = None
    role_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="roleId"), pydantic.Field(alias="roleId")
    ] = None
    resource_group_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="resourceGroupIds"),
        pydantic.Field(alias="resourceGroupIds"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
