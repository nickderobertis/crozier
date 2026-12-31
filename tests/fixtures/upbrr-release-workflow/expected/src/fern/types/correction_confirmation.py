

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content_binding import ContentBinding
from .correction_field import CorrectionField


class CorrectionConfirmation(UniversalBaseModel):
    current_binding: typing_extensions.Annotated[
        ContentBinding, FieldMetadata(alias="currentBinding"), pydantic.Field(alias="currentBinding")
    ]
    fields: typing.List[CorrectionField]
    previous_bindings: typing_extensions.Annotated[
        typing.Dict[str, ContentBinding],
        FieldMetadata(alias="previousBindings"),
        pydantic.Field(alias="previousBindings"),
    ]
    revision: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
