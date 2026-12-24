

import typing

from .asset import Asset
from .audio import Audio
from .decal import Decal
from .mesh_part import MeshPart
from .model import Model
from .music import Music
from .plugin import Plugin
from .sound_effect import SoundEffect

CreatorStoreAssetAsset = typing.Union[
    typing.Optional[Asset],
    typing.Optional[Audio],
    typing.Optional[Decal],
    typing.Optional[MeshPart],
    typing.Optional[Model],
    typing.Optional[Music],
    typing.Optional[Plugin],
    typing.Optional[SoundEffect],
]
