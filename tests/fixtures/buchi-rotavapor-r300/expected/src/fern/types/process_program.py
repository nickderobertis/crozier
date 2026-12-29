

import typing

from .auto_dest import AutoDest
from .calibration import Calibration
from .cloud_dest import CloudDest
from .dry import Dry
from .manual import Manual
from .method import Method
from .solvent import Solvent
from .tightness_test import TightnessTest
from .timer import Timer

ProcessProgram = typing.Union[Manual, Timer, Solvent, Method, AutoDest, CloudDest, Dry, Calibration, TightnessTest]
