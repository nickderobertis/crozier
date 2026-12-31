

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkspaceUserRow(UniversalBaseModel):
    address: typing.Optional[str] = None
    archived: bool
    archived_until: typing.Optional[str] = None
    avatar_url: typing.Optional[str] = None
    balance: typing.Optional[float] = None
    birthday: typing.Optional[str] = None
    created_at: typing.Optional[str] = None
    created_by: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    ethnicity: typing.Optional[str] = None
    full_name: typing.Optional[str] = None
    gender: typing.Optional[str] = None
    guardian: typing.Optional[str] = None
    id: str
    national_id: typing.Optional[str] = None
    note: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    referred_by: typing.Optional[str] = None
    updated_at: str
    updated_by: typing.Optional[str] = None
    ws_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
