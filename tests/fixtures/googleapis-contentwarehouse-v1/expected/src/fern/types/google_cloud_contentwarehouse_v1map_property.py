

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_contentwarehouse_v1value import GoogleCloudContentwarehouseV1Value


class GoogleCloudContentwarehouseV1MapProperty(UniversalBaseModel):
    """
    Map property value. Represents a structured entries of key value pairs, consisting of field names which map to dynamically typed values.
    """

    fields: typing.Optional[typing.Dict[str, GoogleCloudContentwarehouseV1Value]] = pydantic.Field(default=None)
    """
    Unordered map of dynamically typed values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
