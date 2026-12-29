

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .configurable_data_sink_names import ConfigurableDataSinkNames
from .data_sink_create_component import DataSinkCreateComponent


class DataSinkCreate(UniversalBaseModel):
    """
    Schema for creating a data sink.
    """

    name: str = pydantic.Field()
    """
    The name of the data sink.
    """

    sink_type: ConfigurableDataSinkNames
    component: DataSinkCreateComponent = pydantic.Field()
    """
    Component that implements the data sink
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
