

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AccountDetail(UniversalBaseModel):
    """
    Information about an account.
    """

    id: str
    login: str
    source: str
    state: str
    admin: bool
    email: typing.Optional[str] = None
    login_count: typing_extensions.Annotated[int, FieldMetadata(alias="loginCount"), pydantic.Field(alias="loginCount")]
    shares: int
    last_login: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lastLogin"), pydantic.Field(alias="lastLogin")
    ] = None
    created: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
