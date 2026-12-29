

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.match_result import MatchResult


class UpgradeMediaResponseItem_MatchInProgress(UniversalBaseModel):
    type: typing.Literal["match_in_progress"] = "match_in_progress"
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


class UpgradeMediaResponseItem_DownloadInProgress(UniversalBaseModel):
    type: typing.Literal["download_in_progress"] = "download_in_progress"
    done: int
    total: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UpgradeMediaResponseItem_MatchCompleted(UniversalBaseModel):
    type: typing.Literal["match_completed"] = "match_completed"
    total_picked: int
    matched: int
    unmatched: int
    matches: typing.List[MatchResult]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UpgradeMediaResponseItem_UpgradeCompleted(UniversalBaseModel):
    type: typing.Literal["upgrade_completed"] = "upgrade_completed"
    replaced: int
    skipped: int
    failed: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class UpgradeMediaResponseItem_UpgradeFailed(UniversalBaseModel):
    type: typing.Literal["upgrade_failed"] = "upgrade_failed"
    detail: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


UpgradeMediaResponseItem = typing_extensions.Annotated[
    typing.Union[
        UpgradeMediaResponseItem_MatchInProgress,
        UpgradeMediaResponseItem_DownloadInProgress,
        UpgradeMediaResponseItem_MatchCompleted,
        UpgradeMediaResponseItem_UpgradeCompleted,
        UpgradeMediaResponseItem_UpgradeFailed,
    ],
    pydantic.Field(discriminator="type"),
]
