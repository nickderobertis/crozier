

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class ThirtySixFe1D1C49Bda8F10C9De9Bfabd73C7EResponse(UniversalBaseModel):
    success: typing.Optional[bool] = None
    app_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appVersion"), pydantic.Field(alias="appVersion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
