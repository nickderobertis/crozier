

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProposedField(UniversalBaseModel):
    """
    A single basics/identity field. `fieldPath` is a wire path validated server-side against a
    typed allowlist (e.g. `basics.name`, `basics.location.countryCode`); `value` is the proposed
    text.
    """

    field_path: typing_extensions.Annotated[str, FieldMetadata(alias="fieldPath"), pydantic.Field(alias="fieldPath")]
    value: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
