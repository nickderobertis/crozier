

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_messages_response_data_contacts_value import GetMessagesResponseDataContactsValue


class GetMessagesResponseData(UniversalBaseModel):
    contacts: typing.Optional[typing.Dict[str, GetMessagesResponseDataContactsValue]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
