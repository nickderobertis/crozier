

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_run_response_status import CreateRunResponseStatus


class CreateRunResponse(UniversalBaseModel):
    run_id: typing.Optional[str] = None
    thread_id: typing.Optional[str] = None
    assistant_id: typing.Optional[str] = None
    status: typing.Optional[CreateRunResponseStatus] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    kwargs_: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]], FieldMetadata(alias="kwargs"), pydantic.Field(alias="kwargs")
    ] = None
    created_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
