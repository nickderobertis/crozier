

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PartnershipsFilter(UniversalBaseModel):
    """
    Filter partnerships to return more specific results
    """

    cohort: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return partnerships within the specified cohorts. This is a comma delimited string of years.
    """

    updated_since: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return only records that have been updated since this date and time (ISO 8601 date format)
    """

    delivery_partner_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return partnerships associated to the specified delivery partner or delivery partners. This is a comma delimited string of delivery partner IDs.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
