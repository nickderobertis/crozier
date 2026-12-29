

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VerificationEmail(UniversalBaseModel):
    id: typing.Optional[str] = None
    email: typing.Optional[str] = None
    verified: typing.Optional[bool] = None
    verified_by: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="verifiedBy"), pydantic.Field(alias="verifiedBy")
    ] = None
    verified_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="verifiedAt"), pydantic.Field(alias="verifiedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
