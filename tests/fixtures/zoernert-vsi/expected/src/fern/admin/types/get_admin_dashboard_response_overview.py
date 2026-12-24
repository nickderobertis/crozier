

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetAdminDashboardResponseOverview(UniversalBaseModel):
    total_users: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalUsers"), pydantic.Field(alias="totalUsers")
    ] = None
    admin_users: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="adminUsers"), pydantic.Field(alias="adminUsers")
    ] = None
    active_users: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="activeUsers"), pydantic.Field(alias="activeUsers")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
