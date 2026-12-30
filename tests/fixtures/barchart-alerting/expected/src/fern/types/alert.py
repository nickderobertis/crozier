

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .condition import Condition
from .publisher import Publisher


class Alert(UniversalBaseModel):
    alert_id: typing.Optional[str] = None
    alert_state: typing.Optional[str] = None
    alert_system: typing.Optional[str] = None
    alert_state_key: typing.Optional[str] = None
    alert_type: typing.Optional[str] = None
    alert_behavior: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    user_notes: typing.Optional[str] = None
    system_notes: typing.Optional[typing.Dict[str, typing.Any]] = None
    create_date: typing.Optional[str] = None
    last_trigger_date: typing.Optional[str] = None
    last_start_date: typing.Optional[str] = None
    conditions: typing.Optional[typing.List[Condition]] = None
    publishers: typing.Optional[typing.List[Publisher]] = None
    tracking_server_id: typing.Optional[int] = None
    schedules: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None
    effective_publishers: typing_extensions.Annotated[
        typing.Optional[typing.List[Publisher]],
        FieldMetadata(alias="effectivePublishers"),
        pydantic.Field(alias="effectivePublishers"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
