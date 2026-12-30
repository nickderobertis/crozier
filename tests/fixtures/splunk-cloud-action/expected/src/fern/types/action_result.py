

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .status_state import StatusState


class ActionResult(UniversalBaseModel):
    action_name: typing_extensions.Annotated[str, FieldMetadata(alias="actionName"), pydantic.Field(alias="actionName")]
    message: typing.Optional[str] = None
    state: StatusState
    status_id: typing_extensions.Annotated[str, FieldMetadata(alias="statusId"), pydantic.Field(alias="statusId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
