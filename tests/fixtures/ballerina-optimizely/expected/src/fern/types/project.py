

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .project_platform import ProjectPlatform
from .project_sdks_item import ProjectSdksItem
from .project_status import ProjectStatus
from .project_third_party_platform import ProjectThirdPartyPlatform
from .web_snippet import WebSnippet


class Project(UniversalBaseModel):
    account_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The account the Project is associated with
    """

    confidence_threshold: typing.Optional[float] = pydantic.Field(default=None)
    """
    The significance level at which you would like to declare winning and losing variations. A lower number minimizes the time needed to declare a winning or losing variation, but increases the risk that your results aren't true winners and losers. The precision for this number is up to 4 decimal places
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time that the Project was originally created
    """

    dcp_service_id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The ID of a Dynamic Customer Profile Service associated with this Project
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short description of the Project
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The unique identifier for the Project
    """

    is_classic: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `is_classic` is true it means that the project doesn't have Optimizely X enabled. In other words: this project is Optimizely Classic only. The v2 REST API can only be used for Optimizely X objects (with the exception of Audiences and Projects, which can be shared between Optimizely X and Classic), so when `is_classic` is set to true you will need to use the v1 API
    """

    is_flags_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If is_flags_enabled is true, this project uses the new Flags-First user experience and will use the [Flags API](https://library.optimizely.com/docs/api/flags/v1/index.html) to make changes to entities.
    """

    last_modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The time the Project was last modified
    """

    name: str = pydantic.Field()
    """
    The name of the Project
    """

    platform: typing.Optional[ProjectPlatform] = pydantic.Field(default=None)
    """
    The platform of the Project
    """

    sdks: typing.Optional[typing.List[ProjectSdksItem]] = pydantic.Field(default=None)
    """
    For Full Stack, Mobile, and OTT projects, the language used for the SDK
    """

    socket_token: typing.Optional[str] = pydantic.Field(default=None)
    """
    The token used to identify your mobile app to Optimizely (mobile only)
    """

    status: typing.Optional[ProjectStatus] = pydantic.Field(default=None)
    """
    The current status of the Project
    """

    third_party_platform: typing.Optional[ProjectThirdPartyPlatform] = pydantic.Field(default=None)
    """
    The third party platform with which the project is intended to be used. When this is set, a project might have special restrictions. This can have a value of "salesforce" but defaults to null. In order to set this field, an account must have the third party platforms feature and be a fullstack project.
    """

    web_snippet: typing.Optional[WebSnippet] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
