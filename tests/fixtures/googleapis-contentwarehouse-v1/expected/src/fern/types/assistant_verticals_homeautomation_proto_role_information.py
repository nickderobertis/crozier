

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_role_information_role_type import (
    AssistantVerticalsHomeautomationProtoRoleInformationRoleType,
)


class AssistantVerticalsHomeautomationProtoRoleInformation(UniversalBaseModel):
    """
    Represents the user’s role such as assistant only or manager for a device. Design doc: https://docs.google.com/document/d/1c1hnauEbBfDkywO3GZkI8ejHP765l2tLspmPgckEe2Y/
    """

    iam_check_required: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="iamCheckRequired"),
        pydantic.Field(
            alias="iamCheckRequired",
            description="When true, role_type will be ignored, Nest IAM RPC will called to check authority.",
        ),
    ] = None
    """
    When true, role_type will be ignored, Nest IAM RPC will called to check authority.
    """

    role_type: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoRoleInformationRoleType],
        FieldMetadata(alias="roleType"),
        pydantic.Field(alias="roleType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
