

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .htt_ping_settings import HttPingSettings
from .uid import Uid
from .web_app_credential import WebAppCredential
from .web_app_scope_rule import WebAppScopeRule
from .web_app_script import WebAppScript


class WebApp(UniversalBaseModel):
    uid: typing.Optional[Uid] = None
    url: str = pydantic.Field()
    """
    URL of the web application
    """

    httping_settings: typing_extensions.Annotated[
        typing.Optional[HttPingSettings],
        FieldMetadata(alias="httpingSettings"),
        pydantic.Field(alias="httpingSettings"),
    ] = None
    scope_rules: typing_extensions.Annotated[
        typing.Optional[typing.List[WebAppScopeRule]],
        FieldMetadata(alias="scopeRules"),
        pydantic.Field(alias="scopeRules", description="List of scope rules of the web application"),
    ] = None
    """
    List of scope rules of the web application
    """

    scripts: typing.Optional[typing.List[WebAppScript]] = pydantic.Field(default=None)
    """
    List of session handling scripts assigned to the web application
    """

    credentials: typing.Optional[typing.List[WebAppCredential]] = pydantic.Field(default=None)
    """
    List of SRT credentials assigned to the web application
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
