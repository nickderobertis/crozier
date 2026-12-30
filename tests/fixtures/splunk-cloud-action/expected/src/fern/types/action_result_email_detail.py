

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .action_result_email_detail_state import ActionResultEmailDetailState


class ActionResultEmailDetail(UniversalBaseModel):
    email_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="emailAddress"), pydantic.Field(alias="emailAddress")
    ] = None
    state: typing.Optional[ActionResultEmailDetailState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
