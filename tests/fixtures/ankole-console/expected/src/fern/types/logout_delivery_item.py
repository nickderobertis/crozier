

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LogoutDeliveryItem(UniversalBaseModel):
    attempt_count: int
    deadline: str
    delivered_at: typing.Optional[str] = None
    id: str
    last_attempt_at: typing.Optional[str] = None
    last_error: typing.Optional[str] = None
    next_attempt_at: typing.Optional[str] = None
    principal_uid: str
    session_id: str
    status: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
