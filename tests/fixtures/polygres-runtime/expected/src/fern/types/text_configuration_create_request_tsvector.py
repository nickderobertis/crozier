

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TextConfigurationCreateRequestTsvector_Existing(UniversalBaseModel):
    mode: typing.Literal["existing"] = "existing"
    column: str
    language: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class TextConfigurationCreateRequestTsvector_Generate(UniversalBaseModel):
    mode: typing.Literal["generate"] = "generate"
    generated_column: str
    language: typing.Optional[str] = None
    source_columns: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


TextConfigurationCreateRequestTsvector = typing_extensions.Annotated[
    typing.Union[TextConfigurationCreateRequestTsvector_Existing, TextConfigurationCreateRequestTsvector_Generate],
    pydantic.Field(discriminator="mode"),
]
