

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .split_category import SplitCategory
from .split_document_input import SplitDocumentInput
from .split_result_response import SplitResultResponse


class SplitJobResponse(UniversalBaseModel):
    """
    A document split job.
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the split job.
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    project_id: str = pydantic.Field()
    """
    Project ID this job belongs to.
    """

    user_id: str = pydantic.Field()
    """
    User ID who created this job.
    """

    document_input: SplitDocumentInput = pydantic.Field()
    """
    Document that was split.
    """

    categories: typing.List[SplitCategory] = pydantic.Field()
    """
    Categories used for splitting.
    """

    status: str = pydantic.Field()
    """
    Current status of the job. Valid values are: pending, processing, completed, failed.
    """

    result: typing.Optional[SplitResultResponse] = pydantic.Field(default=None)
    """
    Split result (available when status is COMPLETED).
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message if the job failed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
