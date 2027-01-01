

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MasterProfileAdditionalItem(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    issuer: typing.Optional[str] = None
    date: typing.Optional[str] = None
    link: typing.Optional[str] = None
    reference_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="referenceId"), pydantic.Field(alias="referenceId")
    ] = None
    description: typing.Optional[str] = None
    details: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
