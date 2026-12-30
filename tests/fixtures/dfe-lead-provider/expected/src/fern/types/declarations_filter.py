

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeclarationsFilter(UniversalBaseModel):
    """
    Refine participant declarations to return.
    """

    cohort: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return participant declarations associated to the specified cohort or cohorts. This is a comma delimited string of years.
    """

    participant_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return participant declarations associated to the specified participant ID. This is a comma delimited string where multiple participant IDs can be specified.
    """

    delivery_partner_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return participant declarations associated to the specified delivery partner or delivery partners. This is a comma delimited string of delivery partner IDs.
    """

    updated_since: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return only records that have been updated since this date and time (ISO 8601 date format).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
