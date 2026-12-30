

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2ntpclient_status_response_state import GetApiV2NtpclientStatusResponseState


class GetApiV2NtpclientStatusResponse(UniversalBaseModel):
    state: typing.Optional[GetApiV2NtpclientStatusResponseState] = None
    robot_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="robotTime"), pydantic.Field(alias="robotTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
