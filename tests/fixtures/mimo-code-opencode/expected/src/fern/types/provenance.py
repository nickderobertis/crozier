

import typing

from .hook_provenance import HookProvenance
from .machine_provenance import MachineProvenance

Provenance = typing.Union[HookProvenance, MachineProvenance]
