

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .account import Account
from .account_record_directory import AccountRecordDirectory
from .account_record_pending import AccountRecordPending
from .account_record_record_type import AccountRecordRecordType
from .receipt import Receipt


class AccountRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[AccountRecordRecordType], FieldMetadata(alias="recordType"), pydantic.Field(alias="recordType")
    ] = None
    account: typing.Optional[Account] = None
    directory: typing.Optional[AccountRecordDirectory] = None
    pending: typing.Optional[AccountRecordPending] = None
    receipt: typing.Optional[Receipt] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
