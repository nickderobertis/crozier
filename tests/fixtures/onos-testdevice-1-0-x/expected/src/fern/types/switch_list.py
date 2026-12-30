

import typing

from .switch import Switch

SwitchList = typing.List[Switch]
"""
A managed device in the fabric - this is an example of a top level list with a double keyed sublist (port).
For some extra complexity the switch is leaf-reffed to switch-model which restricts the choice of port.
Additionally the choice of switch-model and port restrict the port-speed that can be chosen.
The leaf refs alone do not give enough restriction on the port selection (as they can't contain
predicates) and so an additonal must rule is given that enforces the predicate.
As a helper to the ROC-GUI the `leaf-selection` extension is given in this case to select
valid options for enumerated values in the context of a predicate (list)
"""
