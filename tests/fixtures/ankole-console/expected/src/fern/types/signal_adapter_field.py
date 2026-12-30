

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json_value import JsonValue
from .localized_text import LocalizedText
from .signal_adapter_field_option import SignalAdapterFieldOption
from .signal_adapter_field_requirement import SignalAdapterFieldRequirement
from .signal_adapter_field_validation import SignalAdapterFieldValidation


class SignalAdapterField(UniversalBaseModel):
    advanced: typing.Optional[bool] = None
    default: typing.Optional[JsonValue] = None
    description: typing.Optional[LocalizedText] = None
    encrypted: typing.Optional[bool] = None
    label: typing.Optional[LocalizedText] = None
    max: typing.Optional[int] = None
    min: typing.Optional[int] = None
    options: typing.Optional[typing.List[SignalAdapterFieldOption]] = None
    path: str
    required: typing.Optional[bool] = None
    required_when: typing_extensions.Annotated[
        typing.Optional[typing.List[SignalAdapterFieldRequirement]],
        FieldMetadata(alias="requiredWhen"),
        pydantic.Field(alias="requiredWhen"),
    ] = None
    type: str
    validation: typing.Optional[SignalAdapterFieldValidation] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
