

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_preparation_progress import UpdatePreparationProgress


class SpUpdateStatusPreparing(UniversalBaseModel):
    """
    The SP is preparing to receive an update.

    May or may not include progress, depending on the capabilities of the component being updated.
    """

    id: str
    progress: typing.Optional[UpdatePreparationProgress] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
