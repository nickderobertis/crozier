

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cannotbevoided_description import CannotbevoidedDescription
from .previouslycaptured_description import PreviouslycapturedDescription
from .previouslyvoided_description import PreviouslyvoidedDescription


class Authorizationsvoid422Details_PreviouslyCaptured(UniversalBaseModel):
    issue: typing.Literal["PREVIOUSLY_CAPTURED"] = "PREVIOUSLY_CAPTURED"
    description: typing.Optional[PreviouslycapturedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsvoid422Details_PreviouslyVoided(UniversalBaseModel):
    issue: typing.Literal["PREVIOUSLY_VOIDED"] = "PREVIOUSLY_VOIDED"
    description: typing.Optional[PreviouslyvoidedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class Authorizationsvoid422Details_CannotBeVoided(UniversalBaseModel):
    issue: typing.Literal["CANNOT_BE_VOIDED"] = "CANNOT_BE_VOIDED"
    description: typing.Optional[CannotbevoidedDescription] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


Authorizationsvoid422Details = typing_extensions.Annotated[
    typing.Union[
        Authorizationsvoid422Details_PreviouslyCaptured,
        Authorizationsvoid422Details_PreviouslyVoided,
        Authorizationsvoid422Details_CannotBeVoided,
    ],
    pydantic.Field(discriminator="issue"),
]
