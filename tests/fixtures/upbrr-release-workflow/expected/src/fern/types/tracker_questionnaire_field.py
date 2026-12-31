

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackerQuestionnaireField(UniversalBaseModel):
    help: typing_extensions.Annotated[str, FieldMetadata(alias="Help"), pydantic.Field(alias="Help")]
    key: typing_extensions.Annotated[str, FieldMetadata(alias="Key"), pydantic.Field(alias="Key")]
    kind: typing_extensions.Annotated[str, FieldMetadata(alias="Kind"), pydantic.Field(alias="Kind")]
    label: typing_extensions.Annotated[str, FieldMetadata(alias="Label"), pydantic.Field(alias="Label")]
    options: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="Options"), pydantic.Field(alias="Options")
    ]
    placeholder: typing_extensions.Annotated[
        str, FieldMetadata(alias="Placeholder"), pydantic.Field(alias="Placeholder")
    ]
    required: typing_extensions.Annotated[bool, FieldMetadata(alias="Required"), pydantic.Field(alias="Required")]
    value: typing_extensions.Annotated[str, FieldMetadata(alias="Value"), pydantic.Field(alias="Value")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
