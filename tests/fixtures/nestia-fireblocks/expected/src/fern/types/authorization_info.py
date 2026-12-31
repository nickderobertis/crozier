

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .authorization_groups import AuthorizationGroups
from .authorization_info_logic import AuthorizationInfoLogic


class AuthorizationInfo(UniversalBaseModel):
    """
    The information about your [Transaction Authorization Policy (TAP).](https://developers.fireblocks.com/docs/capabilities#transaction-authorization-policy-tap)
    """

    allow_operator_as_authorizer: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowOperatorAsAuthorizer"),
        pydantic.Field(alias="allowOperatorAsAuthorizer"),
    ] = None
    logic: typing.Optional[AuthorizationInfoLogic] = None
    groups: typing.Optional[typing.List[AuthorizationGroups]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
