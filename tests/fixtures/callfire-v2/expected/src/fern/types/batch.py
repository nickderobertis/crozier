

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .batch_status import BatchStatus


class Batch(UniversalBaseModel):
    """
    A batch represents a group of contacts which can be dialed or texted via call/text broadcast
    """

    broadcast_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="broadcastId"),
        pydantic.Field(alias="broadcastId", description="An id of broadcast which batch belongs to"),
    ] = None
    """
    An id of broadcast which batch belongs to
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    A date and time when batch was created, formatted in unix time milliseconds. Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    An enabled batch. If batch is disabled its contacts remain undialed/untexted
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    A id of a batch
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A batch name
    """

    remaining: typing.Optional[int] = pydantic.Field(default=None)
    """
    A number of contacts remaining undialed/untexted
    """

    size: typing.Optional[int] = pydantic.Field(default=None)
    """
    A total number of contacts in batch
    """

    status: typing.Optional[BatchStatus] = pydantic.Field(default=None)
    """
    A status of batch (NEW, VALIDATING, ERRORS, SOURCE_ERROR, ACTIVE). NEW - batch is queued for validation; VALIDATING - batch is currently validating; ERRORS - batch is processed, some validation errors occurred; SOURCE_ERROR - if contact source is contact list in CallFire system and it has an error; ACTIVE - batch is processed and ready
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
