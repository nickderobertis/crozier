

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_parameters import LlamaParseParameters


class ParseConfiguration(UniversalBaseModel):
    """
    Parse configuration schema.
    """

    id: str = pydantic.Field()
    """
    Unique identifier for the parse configuration
    """

    name: str = pydantic.Field()
    """
    Name of the parse configuration
    """

    source_type: str = pydantic.Field()
    """
    Type of the source (e.g., 'project')
    """

    source_id: str = pydantic.Field()
    """
    ID of the source
    """

    creator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Creator of the configuration
    """

    version: str = pydantic.Field()
    """
    Version of the configuration
    """

    parameters: LlamaParseParameters = pydantic.Field()
    """
    LlamaParseParameters configuration
    """

    created_at: dt.datetime = pydantic.Field()
    """
    Creation timestamp
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    Last update timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
