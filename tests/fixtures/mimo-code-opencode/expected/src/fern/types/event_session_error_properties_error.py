

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .api_error_data import ApiErrorData
from .content_filter_error_data import ContentFilterErrorData
from .context_overflow_error_data import ContextOverflowErrorData
from .invalid_output_error_data import InvalidOutputErrorData
from .message_aborted_error_data import MessageAbortedErrorData
from .message_output_length_error_data import MessageOutputLengthErrorData
from .model_error_data import ModelErrorData
from .provider_auth_error_data import ProviderAuthErrorData
from .structured_output_error_data import StructuredOutputErrorData
from .text_tool_call_error_data import TextToolCallErrorData
from .unknown_error_data import UnknownErrorData


class EventSessionErrorPropertiesError_ProviderAuthError(UniversalBaseModel):
    name: typing.Literal["ProviderAuthError"] = "ProviderAuthError"
    data: ProviderAuthErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_UnknownError(UniversalBaseModel):
    name: typing.Literal["UnknownError"] = "UnknownError"
    data: UnknownErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_MessageOutputLengthError(UniversalBaseModel):
    name: typing.Literal["MessageOutputLengthError"] = "MessageOutputLengthError"
    data: MessageOutputLengthErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_MessageAbortedError(UniversalBaseModel):
    name: typing.Literal["MessageAbortedError"] = "MessageAbortedError"
    data: MessageAbortedErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_StructuredOutputError(UniversalBaseModel):
    name: typing.Literal["StructuredOutputError"] = "StructuredOutputError"
    data: StructuredOutputErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_ContextOverflowError(UniversalBaseModel):
    name: typing.Literal["ContextOverflowError"] = "ContextOverflowError"
    data: ContextOverflowErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_InvalidOutputError(UniversalBaseModel):
    name: typing.Literal["InvalidOutputError"] = "InvalidOutputError"
    data: InvalidOutputErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_TextToolCallError(UniversalBaseModel):
    name: typing.Literal["TextToolCallError"] = "TextToolCallError"
    data: TextToolCallErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_ContentFilterError(UniversalBaseModel):
    name: typing.Literal["ContentFilterError"] = "ContentFilterError"
    data: ContentFilterErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_ModelError(UniversalBaseModel):
    name: typing.Literal["ModelError"] = "ModelError"
    data: ModelErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class EventSessionErrorPropertiesError_ApiError(UniversalBaseModel):
    name: typing.Literal["APIError"] = "APIError"
    data: ApiErrorData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


EventSessionErrorPropertiesError = typing_extensions.Annotated[
    typing.Union[
        EventSessionErrorPropertiesError_ProviderAuthError,
        EventSessionErrorPropertiesError_UnknownError,
        EventSessionErrorPropertiesError_MessageOutputLengthError,
        EventSessionErrorPropertiesError_MessageAbortedError,
        EventSessionErrorPropertiesError_StructuredOutputError,
        EventSessionErrorPropertiesError_ContextOverflowError,
        EventSessionErrorPropertiesError_InvalidOutputError,
        EventSessionErrorPropertiesError_TextToolCallError,
        EventSessionErrorPropertiesError_ContentFilterError,
        EventSessionErrorPropertiesError_ModelError,
        EventSessionErrorPropertiesError_ApiError,
    ],
    pydantic.Field(discriminator="name"),
]
