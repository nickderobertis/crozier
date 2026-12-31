

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .event_plan_replied_properties_permission_mode import EventPlanRepliedPropertiesPermissionMode


class EventPlanRepliedProperties(UniversalBaseModel):
    session_id: typing_extensions.Annotated[str, FieldMetadata(alias="sessionID"), pydantic.Field(alias="sessionID")]
    request_id: typing_extensions.Annotated[str, FieldMetadata(alias="requestID"), pydantic.Field(alias="requestID")]
    approved: bool
    message: typing.Optional[str] = None
    permission_mode: typing_extensions.Annotated[
        typing.Optional[EventPlanRepliedPropertiesPermissionMode],
        FieldMetadata(alias="permissionMode"),
        pydantic.Field(alias="permissionMode"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
