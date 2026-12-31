

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PolicyRuleAuthorizationGroupsGroupsItem(UniversalBaseModel):
    users: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    User ids
    """

    users_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="usersGroups"),
        pydantic.Field(alias="usersGroups", description="Group ids"),
    ] = None
    """
    Group ids
    """

    th: typing.Optional[float] = pydantic.Field(default=None)
    """
    Represents the min amount of entities which are required to approve the transaction, default is 1.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
