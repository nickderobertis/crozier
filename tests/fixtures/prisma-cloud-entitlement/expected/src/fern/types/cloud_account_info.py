

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CloudAccountInfo(UniversalBaseModel):
    """
    Cloud account info linked to an account group
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountId"),
        pydantic.Field(alias="accountId", description="Account ID"),
    ] = None
    """
    Account ID
    """

    cloud_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cloudType"),
        pydantic.Field(alias="cloudType", description="Cloud Type"),
    ] = None
    """
    Cloud Type
    """

    last_modified_by: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastModifiedBy"),
        pydantic.Field(alias="lastModifiedBy", description="Last Modified By"),
    ] = None
    """
    Last Modified By
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
