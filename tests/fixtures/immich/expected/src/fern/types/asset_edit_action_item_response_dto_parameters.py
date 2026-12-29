

import typing

from .crop_parameters import CropParameters
from .mirror_parameters import MirrorParameters
from .rotate_parameters import RotateParameters

AssetEditActionItemResponseDtoParameters = typing.Union[CropParameters, RotateParameters, MirrorParameters]
