

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CriteriaOperand(UniversalBaseModel):
    and_: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="and"), pydantic.Field(alias="and")
    ] = None
    or_: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="or"), pydantic.Field(alias="or")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
