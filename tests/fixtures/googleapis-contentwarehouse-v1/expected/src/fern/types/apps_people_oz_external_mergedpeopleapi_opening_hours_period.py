

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_people_oz_external_mergedpeopleapi_opening_hours_endpoint import (
    AppsPeopleOzExternalMergedpeopleapiOpeningHoursEndpoint,
)


class AppsPeopleOzExternalMergedpeopleapiOpeningHoursPeriod(UniversalBaseModel):
    close: typing.Optional[AppsPeopleOzExternalMergedpeopleapiOpeningHoursEndpoint] = None
    open: typing.Optional[AppsPeopleOzExternalMergedpeopleapiOpeningHoursEndpoint] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
