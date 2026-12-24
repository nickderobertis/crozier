

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class GetAdminAnalyticsMonthlyResponseItem(UniversalBaseModel):
    month: typing.Optional[str] = None
    api_calls: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="apiCalls"), pydantic.Field(alias="apiCalls")
    ] = None
    file_uploads: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="fileUploads"), pydantic.Field(alias="fileUploads")
    ] = None
    new_users: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="newUsers"), pydantic.Field(alias="newUsers")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
