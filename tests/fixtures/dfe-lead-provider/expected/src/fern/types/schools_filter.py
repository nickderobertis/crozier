

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SchoolsFilter(UniversalBaseModel):
    """
    Filter schools to return more specific results
    """

    cohort: str = pydantic.Field()
    """
    Return schools within the specified cohort.
    """

    urn: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return a school with the specified Unique Reference Number (URN).
    """

    updated_since: typing.Optional[str] = pydantic.Field(default=None)
    """
    Return only records that have been updated since this date and time (ISO 8601 date format)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
