

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_navboost_craps_aging_data_aging_age_bucket import QualityNavboostCrapsAgingDataAgingAgeBucket


class QualityNavboostCrapsAgingData(UniversalBaseModel):
    last_month_bucket: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsAgingDataAgingAgeBucket],
        FieldMetadata(alias="lastMonthBucket"),
        pydantic.Field(
            alias="lastMonthBucket", description="Documents with byline date younger than month at the event time."
        ),
    ] = None
    """
    Documents with byline date younger than month at the event time.
    """

    last_week_bucket: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsAgingDataAgingAgeBucket],
        FieldMetadata(alias="lastWeekBucket"),
        pydantic.Field(
            alias="lastWeekBucket", description="Documents with byline date younger than week at the event time."
        ),
    ] = None
    """
    Documents with byline date younger than week at the event time.
    """

    last_year_bucket: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsAgingDataAgingAgeBucket],
        FieldMetadata(alias="lastYearBucket"),
        pydantic.Field(
            alias="lastYearBucket", description="Documents with byline date younger than year at the event time."
        ),
    ] = None
    """
    Documents with byline date younger than year at the event time.
    """

    year_plus_bucket: typing_extensions.Annotated[
        typing.Optional[QualityNavboostCrapsAgingDataAgingAgeBucket],
        FieldMetadata(alias="yearPlusBucket"),
        pydantic.Field(
            alias="yearPlusBucket", description="Documents with byline date older than year at the event time."
        ),
    ] = None
    """
    Documents with byline date older than year at the event time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
