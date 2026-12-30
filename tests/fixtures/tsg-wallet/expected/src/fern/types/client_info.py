

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ClientInfo(UniversalBaseModel):
    sub: str
    name: str
    email: str
    did_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="didId"), pydantic.Field(alias="didId")
    ] = None
    roles: typing.List[str]
    refresh_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="refreshToken"), pydantic.Field(alias="refreshToken")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
