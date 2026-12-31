

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class CreateDeviceInvitesRequestBodyItem(UniversalBaseModel):
    multi_use: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="multiUse"),
        pydantic.Field(
            alias="multiUse",
            description="Whether the invite can be accepted more than once.\nWhen set to `true`, it results in an invite that can be accepted up to 1,000 times.",
        ),
    ] = None
    """
    Whether the invite can be accepted more than once.
    When set to `true`, it results in an invite that can be accepted up to 1,000 times.
    """

    allow_exit_node: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowExitNode"),
        pydantic.Field(
            alias="allowExitNode",
            description="Whether the invited user can use the device as an exit node when it advertises as one.",
        ),
    ] = None
    """
    Whether the invited user can use the device as an exit node when it advertises as one.
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    The email to send the created invite to.
    If not set, the endpoint generates and returns an invite URL (but doesn't send it out).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
