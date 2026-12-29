

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class HtcToken(UniversalBaseModel):
    token_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tokenValue"),
        pydantic.Field(alias="tokenValue", description="JWT Token"),
    ] = None
    """
    JWT Token
    """

    expires_in: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expiresIn"),
        pydantic.Field(alias="expiresIn", description="Number of seconds until this token expires"),
    ] = None
    """
    Number of seconds until this token expires
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
