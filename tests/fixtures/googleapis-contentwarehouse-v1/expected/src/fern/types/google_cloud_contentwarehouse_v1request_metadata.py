

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1user_info import GoogleCloudContentwarehouseV1UserInfo


class GoogleCloudContentwarehouseV1RequestMetadata(UniversalBaseModel):
    """
    Meta information is used to improve the performance of the service.
    """

    user_info: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1UserInfo],
        FieldMetadata(alias="userInfo"),
        pydantic.Field(alias="userInfo", description="Provides user unique identification and groups information."),
    ] = None
    """
    Provides user unique identification and groups information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
