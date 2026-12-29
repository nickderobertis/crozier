

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sub_accounts_array import SubAccountsArray
from .subaccounts_response_result import SubaccountsResponseResult


class SubaccountsResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serverTime"),
        pydantic.Field(alias="serverTime", description="Server time in Coordinated Universal Time (UTC)"),
    ] = None
    """
    Server time in Coordinated Universal Time (UTC)
    """

    result: typing.Optional[SubaccountsResponseResult] = pydantic.Field(default=None)
    """
    Possible values for the result of the request
    """

    master_account_uid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="masterAccountUid"),
        pydantic.Field(alias="masterAccountUid", description="Master account UID"),
    ] = None
    """
    Master account UID
    """

    subaccounts: typing.Optional[typing.List[SubAccountsArray]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
