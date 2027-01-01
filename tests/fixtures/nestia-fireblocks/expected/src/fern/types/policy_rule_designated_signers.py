

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PolicyRuleDesignatedSigners(UniversalBaseModel):
    """
    Set of ids representing the users who signs transactions that match a specific rule
    """

    users: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Set of users ids
    """

    users_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="usersGroups"),
        pydantic.Field(alias="usersGroups", description="Set of group ids"),
    ] = None
    """
    Set of group ids
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
