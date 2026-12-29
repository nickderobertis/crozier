

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_record_slug import RunRecordSlug


class RunRecordSubmissionModel(UniversalBaseModel):
    """
    A submission selects exactly one route: a Hub provider, or a reviewed endpoint connection with its native wire API style.
    """

    id: str
    provider: typing.Optional[RunRecordSlug] = None
    connection: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reviewed endpoint connection this submission selected
    """

    model_api: typing.Optional[str] = pydantic.Field(default=None)
    """
    Native Harbor agent argument value that selects the wire API style
    """

    reasoning_effort: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
