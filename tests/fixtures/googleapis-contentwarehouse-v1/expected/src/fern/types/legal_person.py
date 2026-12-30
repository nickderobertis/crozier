

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LegalPerson(UniversalBaseModel):
    description: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Description"), pydantic.Field(alias="Description")
    ] = None
    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="LastName"), pydantic.Field(alias="LastName")
    ] = None
    other_names: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="OtherNames"), pydantic.Field(alias="OtherNames")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
