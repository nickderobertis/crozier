

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_profile_write_request import ModelProfileWriteRequest
from .oidc_client_item_type import OidcClientItemType


class OidcClientItem(UniversalBaseModel):
    allow_insecure_local_logout: bool
    allowed_group_ids: typing.List[str]
    allowed_identity_provider_ids: typing.List[str]
    allowed_models: typing.Dict[str, ModelProfileWriteRequest]
    backchannel_logout_session_required: bool
    backchannel_logout_uri: typing.Optional[str] = None
    enabled: bool
    id: str
    inserted_at: dt.datetime
    name: str
    post_logout_redirect_uris: typing.List[str]
    redirect_uris: typing.List[str]
    scopes: typing.List[str]
    type: OidcClientItemType
    updated_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
