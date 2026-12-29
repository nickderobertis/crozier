

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .account_group_v1 import AccountGroupV1


class AccountGroupPage(UniversalBaseModel):
    content: typing.Optional[typing.List[AccountGroupV1]] = None
    next_page_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nextPageToken"), pydantic.Field(alias="nextPageToken")
    ] = None
    next_page_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nextPageUrl"), pydantic.Field(alias="nextPageUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
