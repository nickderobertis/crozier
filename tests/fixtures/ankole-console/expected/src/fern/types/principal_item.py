

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .principal_item_status import PrincipalItemStatus
from .principal_item_type import PrincipalItemType
from .principal_local_credential import PrincipalLocalCredential


class PrincipalItem(UniversalBaseModel):
    avatar_url: typing.Optional[str] = None
    display_name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    has_external_identity: bool
    inserted_at: str
    local_credential: typing.Optional[PrincipalLocalCredential] = None
    status: PrincipalItemStatus
    type: PrincipalItemType
    uid: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
