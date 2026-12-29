

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .spot_object import SpotObject


class SpotPlantedDifference(UniversalBaseModel):
    """
    One ground-truth difference between scene A and scene B.

    ``scene_a_object`` / ``scene_b_object`` is ``None`` for an added object
    (absent from A) or a removed object (absent from B). ``attribute_name``
    names the changed dimension for ``attribute_changed`` and is ``None``
    otherwise.
    """

    kind: str
    description: str
    scene_a_object: typing.Optional[SpotObject] = None
    scene_b_object: typing.Optional[SpotObject] = None
    attribute_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
