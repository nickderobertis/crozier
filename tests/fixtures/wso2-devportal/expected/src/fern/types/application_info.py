

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_info_attributes import ApplicationInfoAttributes


class ApplicationInfo(UniversalBaseModel):
    application_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="applicationId"), pydantic.Field(alias="applicationId")
    ] = None
    name: typing.Optional[str] = None
    throttling_policy: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="throttlingPolicy"), pydantic.Field(alias="throttlingPolicy")
    ] = None
    description: typing.Optional[str] = None
    status: typing.Optional[str] = None
    groups: typing.Optional[typing.List[str]] = None
    subscription_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="subscriptionCount"), pydantic.Field(alias="subscriptionCount")
    ] = None
    attributes: typing.Optional[ApplicationInfoAttributes] = None
    owner: typing.Optional[str] = None
    created_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdTime"), pydantic.Field(alias="createdTime")
    ] = None
    updated_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedTime"), pydantic.Field(alias="updatedTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
