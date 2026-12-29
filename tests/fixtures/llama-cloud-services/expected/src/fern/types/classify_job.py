

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .classifier_rule import ClassifierRule
from .classify_parsing_configuration import ClassifyParsingConfiguration
from .status_enum import StatusEnum


class ClassifyJob(UniversalBaseModel):
    """
    A classify job.
    """

    status: StatusEnum = pydantic.Field()
    """
    The status of the classify job
    """

    effective_at: typing.Optional[dt.datetime] = None
    job_record_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The job record ID associated with this status, if any.
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message for the latest job attempt, if any.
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

    rules: typing.List[ClassifierRule] = pydantic.Field()
    """
    The rules to classify the files
    """

    user_id: str = pydantic.Field()
    """
    The ID of the user
    """

    project_id: str = pydantic.Field()
    """
    The ID of the project
    """

    parsing_configuration: typing.Optional[ClassifyParsingConfiguration] = pydantic.Field(default=None)
    """
    The configuration for the parsing job
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
