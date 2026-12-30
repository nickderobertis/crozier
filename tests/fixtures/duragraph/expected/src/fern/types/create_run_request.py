

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_run_request_stream_mode_item import CreateRunRequestStreamModeItem


class CreateRunRequest(UniversalBaseModel):
    assistant_id: str
    thread_id: typing.Optional[str] = None
    input: typing.Optional[typing.Dict[str, typing.Any]] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    config: typing.Optional[typing.Dict[str, typing.Any]] = None
    kwargs_: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="kwargs"), pydantic.Field(alias="kwargs")
    ] = None
    stream_mode: typing.Optional[typing.List[CreateRunRequestStreamModeItem]] = None
    on_completion: typing.Optional[str] = None
    interrupt_before: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Node IDs to interrupt before execution
    """

    interrupt_after: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Node IDs to interrupt after execution
    """

    webhook: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
