

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AuthConfigOauthConfig(UniversalBaseModel):
    """
    Config for user oauth. This data type is not supported in Gemini API.
    """

    access_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accessToken"),
        pydantic.Field(
            alias="accessToken",
            description="Access token for extension endpoint. Only used to propagate token from [[ExecuteExtensionRequest.runtime_auth_config]] at request time.",
        ),
    ] = None
    """
    Access token for extension endpoint. Only used to propagate token from [[ExecuteExtensionRequest.runtime_auth_config]] at request time.
    """

    service_account: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceAccount"),
        pydantic.Field(
            alias="serviceAccount",
            description="The service account used to generate access tokens for executing the Extension. - If the service account is specified, the `iam.serviceAccounts.getAccessToken` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the provided service account.",
        ),
    ] = None
    """
    The service account used to generate access tokens for executing the Extension. - If the service account is specified, the `iam.serviceAccounts.getAccessToken` permission should be granted to Vertex AI Extension Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) on the provided service account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
