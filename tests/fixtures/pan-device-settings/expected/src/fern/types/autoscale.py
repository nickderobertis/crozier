

import typing

from .autoscale_device import AutoscaleDevice
from .autoscale_folder import AutoscaleFolder
from .autoscale_snippet import AutoscaleSnippet

Autoscale = typing.Union[AutoscaleFolder, AutoscaleSnippet, AutoscaleDevice]
