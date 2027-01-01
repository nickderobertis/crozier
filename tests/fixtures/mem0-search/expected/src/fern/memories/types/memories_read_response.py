

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MemoriesReadResponse(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier for the memory
    """

    memory: typing.Optional[str] = pydantic.Field(default=None)
    """
    The content of the memory
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Identifier of the user associated with this memory
    """

    agent_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The agent ID associated with the memory, if any
    """

    app_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The app ID associated with the memory, if any
    """

    run_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The run ID associated with the memory, if any
    """

    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hash of the memory content
    """

    metadata: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Additional metadata associated with the memory
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when the memory was created
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp of when the memory was last updated
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
