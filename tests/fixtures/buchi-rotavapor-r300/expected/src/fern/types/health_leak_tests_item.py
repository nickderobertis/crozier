

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .health_leak_tests_item_results import HealthLeakTestsItemResults


class HealthLeakTestsItem(UniversalBaseModel):
    """
    Leak test.
    """

    abs_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="absTime"),
        pydantic.Field(
            alias="absTime", description="Date and time of the leak test in ISO 8601 format, e.g. 2017-03-13T15:17:03"
        ),
    ] = None
    """
    Date and time of the leak test in ISO 8601 format, e.g. 2017-03-13T15:17:03
    """

    operating_time_counter: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="operatingTimeCounter"),
        pydantic.Field(alias="operatingTimeCounter", description="Total power on hours."),
    ] = None
    """
    Total power on hours.
    """

    results: typing.Optional[HealthLeakTestsItemResults] = pydantic.Field(default=None)
    """
    Test results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
