

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stored_release_corrections_v1 import StoredReleaseCorrectionsV1


class ReleaseCorrectionsSnapshot(UniversalBaseModel):
    corrections: StoredReleaseCorrectionsV1
    revision: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
