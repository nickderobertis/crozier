

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DeliveryPartnersFilter(UniversalBaseModel):
    """
    Filter delivery partners to return more specific results
    """

    cohort: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return delivery partners from the specified cohort or cohorts. This is a comma delimited string of years.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
