

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TimeBucketsResponseDto(UniversalBaseModel):
    count: int = pydantic.Field()
    """
    Number of assets in this time bucket
    """

    time_bucket: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="timeBucket"),
        pydantic.Field(
            alias="timeBucket",
            description="Time bucket identifier in YYYY-MM-DD format representing the start of the time period",
        ),
    ]
    """
    Time bucket identifier in YYYY-MM-DD format representing the start of the time period
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
