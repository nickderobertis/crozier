

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepeatableType(UniversalBaseModel):
    initiate_test: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="initiateTest"), pydantic.Field(alias="initiateTest")
    ] = None
    cancel_test: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cancelTest"), pydantic.Field(alias="cancelTest")
    ] = None
    name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
