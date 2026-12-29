

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .classification_result import ClassificationResult


class FileClassification(UniversalBaseModel):
    """
    A file classification.
    """

    id: str = pydantic.Field()
    """
    Unique identifier
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    classify_job_id: str = pydantic.Field()
    """
    The ID of the classify job
    """

    file_id: str = pydantic.Field()
    """
    The ID of the classified file
    """

    result: typing.Optional[ClassificationResult] = pydantic.Field(default=None)
    """
    The classification result
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
