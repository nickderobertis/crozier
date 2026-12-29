

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .add_action_send_request_config_type import AddActionSendRequestConfigType


class AddActionSendRequestConfig(UniversalBaseModel):
    type: typing.Optional[AddActionSendRequestConfigType] = None
    to: typing.Optional[str] = None
    subject: str
    text: typing.Optional[str] = None
    html: typing.Optional[str] = None
    from_: typing_extensions.Annotated[str, FieldMetadata(alias="from"), pydantic.Field(alias="from")]
    key: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
