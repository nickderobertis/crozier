

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .submission_meta import SubmissionMeta


class Submission(UniversalBaseModel):
    id: typing.Optional[float] = pydantic.Field(default=None)
    """
    Unique submission ID
    """

    form_id: typing.Optional[float] = pydantic.Field(default=None)
    """
    ID of the parent form
    """

    completion_time: typing.Optional[float] = pydantic.Field(default=None)
    """
    Time taken to complete the form in seconds
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Contains form field responses plus metadata (status, created_at, id)
    """

    meta: typing.Optional[SubmissionMeta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
