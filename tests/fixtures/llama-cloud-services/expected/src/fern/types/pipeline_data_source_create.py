

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PipelineDataSourceCreate(UniversalBaseModel):
    """
    Schema for creating an association between a data source and a pipeline.
    """

    data_source_id: str = pydantic.Field()
    """
    The ID of the data source.
    """

    sync_interval: typing.Optional[float] = pydantic.Field(default=None)
    """
    The interval at which the data source should be synced. Valid values are: 21600, 43200, 86400
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
