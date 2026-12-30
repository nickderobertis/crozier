

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AccountGroupCriteria(UniversalBaseModel):
    account_group_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="accountGroupIds"),
        pydantic.Field(
            alias="accountGroupIds",
            description="AccountGroup Ids. Search returns only matching records in the response ",
        ),
    ] = None
    """
    AccountGroup Ids. Search returns only matching records in the response 
    """

    include_child_account_groups: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="includeChildAccountGroups"),
        pydantic.Field(
            alias="includeChildAccountGroups",
            description="Fetch child account groups for the parent account group ids defined in #accountGroupIds filter. ",
        ),
    ] = None
    """
    Fetch child account groups for the parent account group ids defined in #accountGroupIds filter. 
    """

    exclude_auto_created: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="excludeAutoCreated"),
        pydantic.Field(
            alias="excludeAutoCreated",
            description="Exclude auto created account groups.  Note that if excludeAutoCreated is set to true AUTO_CREATED field will always be included in the response irrespective of the #includefields criteria ",
        ),
    ] = None
    """
    Exclude auto created account groups.  Note that if excludeAutoCreated is set to true AUTO_CREATED field will always be included in the response irrespective of the #includefields criteria 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
