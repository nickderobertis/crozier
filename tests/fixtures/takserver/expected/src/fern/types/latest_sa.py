

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LatestSa(UniversalBaseModel):
    enable: typing.Optional[bool] = None
    validate_client_uid: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="validateClientUid"), pydantic.Field(alias="validateClientUid")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
