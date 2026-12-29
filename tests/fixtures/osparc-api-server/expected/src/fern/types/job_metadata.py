

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_id import JobId
from .meta_value_type import MetaValueType


class JobMetadata(UniversalBaseModel):
    job_id: JobId = pydantic.Field()
    """
    Parent Job
    """

    metadata: typing.Dict[str, MetaValueType] = pydantic.Field()
    """
    Custom key-value map
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Link to get this resource (self)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
