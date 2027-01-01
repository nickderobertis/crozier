

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.o_auth_app import OAuthApp


class ListOAuthAppsResponse(UniversalBaseModel):
    oauth_apps: typing_extensions.Annotated[
        typing.Optional[typing.List[OAuthApp]], FieldMetadata(alias="oauthApps"), pydantic.Field(alias="oauthApps")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
