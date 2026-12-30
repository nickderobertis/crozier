

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_type_date_time import GoogleTypeDateTime


class GoogleCloudContentwarehouseV1DateTimeArray(UniversalBaseModel):
    """
    DateTime values.
    """

    values: typing.Optional[typing.List[GoogleTypeDateTime]] = pydantic.Field(default=None)
    """
    List of datetime values. Both OffsetDateTime and ZonedDateTime are supported.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
