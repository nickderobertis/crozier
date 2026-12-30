

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AccountGroupV1(UniversalBaseModel):
    """
    Model for Account Group
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Account Group ID
    """

    name: str = pydantic.Field()
    """
    Name
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description
    """

    last_modified_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModifiedBy"),
        pydantic.Field(alias="lastModifiedBy", description="Last Modified By"),
    ] = None
    """
    Last Modified By
    """

    last_modified_ts: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lastModifiedTs"),
        pydantic.Field(alias="lastModifiedTs", description="Last Modified Time"),
    ] = None
    """
    Last Modified Time
    """

    account_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="accountIds"),
        pydantic.Field(alias="accountIds", description="Cloud Account IDs"),
    ]
    """
    Cloud Account IDs
    """

    non_onboarded_cloud_account_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="nonOnboardedCloudAccountIds"),
        pydantic.Field(alias="nonOnboardedCloudAccountIds", description="Non Onboarded Cloud Account IDs"),
    ] = None
    """
    Non Onboarded Cloud Account IDs
    """

    auto_created: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoCreated"),
        pydantic.Field(
            alias="autoCreated",
            description="Boolean read-only attribute to indicate if account group is automatically created",
        ),
    ] = None
    """
    Boolean read-only attribute to indicate if account group is automatically created
    """

    cloud_account_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cloudAccountCount"),
        pydantic.Field(
            alias="cloudAccountCount", description="Number of cloud accounts associated with this account group"
        ),
    ] = None
    """
    Number of cloud accounts associated with this account group
    """

    parent_group_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="parentGroupId"),
        pydantic.Field(alias="parentGroupId", description="Parent Group ID"),
    ] = None
    """
    Parent Group ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
