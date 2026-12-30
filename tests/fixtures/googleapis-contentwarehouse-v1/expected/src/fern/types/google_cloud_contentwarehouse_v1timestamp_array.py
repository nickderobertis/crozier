

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_contentwarehouse_v1timestamp_value import GoogleCloudContentwarehouseV1TimestampValue


class GoogleCloudContentwarehouseV1TimestampArray(UniversalBaseModel):
    """
    Timestamp values.
    """

    values: typing.Optional[typing.List[GoogleCloudContentwarehouseV1TimestampValue]] = pydantic.Field(default=None)
    """
    List of timestamp values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
