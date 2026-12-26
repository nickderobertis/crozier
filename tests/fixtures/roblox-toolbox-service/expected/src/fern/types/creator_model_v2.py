

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreatorModelV2(UniversalBaseModel):
    """
    Model representing a creator.
    """

    creator: typing.Optional[str] = pydantic.Field(default=None)
    """
    Deprecated: Please refer to the 'userId' and 'groupId' properties instead.
    The creator type and ID. E.g. user/123 or group/456.
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="userId"),
        pydantic.Field(
            alias="userId", description="The User ID of the creator. Required if the asset is individual-user-owned."
        ),
    ] = None
    """
    The User ID of the creator. Required if the asset is individual-user-owned.
    """

    group_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="groupId"),
        pydantic.Field(alias="groupId", description="The Group ID. Required if the asset is group-owned."),
    ] = None
    """
    The Group ID. Required if the asset is group-owned.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The creator's name.
    """

    verified: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the creator is verified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
