

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MemoriesUpdateResponse(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the updated memory
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    The updated text content of the memory
    """

    user_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The user ID associated with the memory, if any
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
