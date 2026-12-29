

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AddGoogleMediaResponseItem_ImportInProgress(UniversalBaseModel):
    type: typing.Literal["import_in_progress"] = "import_in_progress"
    phase: str
    done: int
    total: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AddGoogleMediaResponseItem_ImportCompleted(UniversalBaseModel):
    type: typing.Literal["import_completed"] = "import_completed"
    names: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class AddGoogleMediaResponseItem_ImportFailed(UniversalBaseModel):
    type: typing.Literal["import_failed"] = "import_failed"
    detail: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


AddGoogleMediaResponseItem = typing_extensions.Annotated[
    typing.Union[
        AddGoogleMediaResponseItem_ImportInProgress,
        AddGoogleMediaResponseItem_ImportCompleted,
        AddGoogleMediaResponseItem_ImportFailed,
    ],
    pydantic.Field(discriminator="type"),
]
