

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_key import ApplicationKey
from .application_token_type import ApplicationTokenType
from .scope_info import ScopeInfo


class Application(UniversalBaseModel):
    application_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="applicationId"), pydantic.Field(alias="applicationId")
    ] = None
    name: str
    throttling_policy: typing_extensions.Annotated[
        str, FieldMetadata(alias="throttlingPolicy"), pydantic.Field(alias="throttlingPolicy")
    ]
    description: typing.Optional[str] = None
    token_type: typing_extensions.Annotated[
        typing.Optional[ApplicationTokenType],
        FieldMetadata(alias="tokenType"),
        pydantic.Field(
            alias="tokenType",
            description="Type of the access token generated for this application.\n\n**OAUTH:** A UUID based access token\n**JWT:** A self-contained, signed JWT based access token which is issued by default.",
        ),
    ] = None
    """
    Type of the access token generated for this application.
    
    **OAUTH:** A UUID based access token
    **JWT:** A self-contained, signed JWT based access token which is issued by default.
    """

    status: typing.Optional[str] = None
    groups: typing.Optional[typing.List[str]] = None
    subscription_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="subscriptionCount"), pydantic.Field(alias="subscriptionCount")
    ] = None
    keys: typing.Optional[typing.List[ApplicationKey]] = None
    attributes: typing.Optional[typing.Dict[str, str]] = None
    subscription_scopes: typing_extensions.Annotated[
        typing.Optional[typing.List[ScopeInfo]],
        FieldMetadata(alias="subscriptionScopes"),
        pydantic.Field(alias="subscriptionScopes"),
    ] = None
    owner: typing.Optional[str] = pydantic.Field(default=None)
    """
    Application created user
    """

    hash_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="hashEnabled"), pydantic.Field(alias="hashEnabled")
    ] = None
    created_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="createdTime"), pydantic.Field(alias="createdTime")
    ] = None
    updated_time: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="updatedTime"), pydantic.Field(alias="updatedTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
