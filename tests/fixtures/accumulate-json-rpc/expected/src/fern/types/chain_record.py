

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .chain_record_record_type import ChainRecordRecordType
from .chain_type import ChainType
from .hash import Hash


class ChainRecord(UniversalBaseModel):
    record_type: typing_extensions.Annotated[
        typing.Optional[ChainRecordRecordType], FieldMetadata(alias="recordType"), pydantic.Field(alias="recordType")
    ] = None
    name: typing.Optional[str] = None
    type: typing.Optional[ChainType] = None
    count: typing.Optional[int] = None
    state: typing.Optional[typing.List[Hash]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
