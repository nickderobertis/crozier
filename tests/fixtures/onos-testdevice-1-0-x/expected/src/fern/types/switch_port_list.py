

import typing

from .switch_port import SwitchPort

SwitchPortList = typing.List[SwitchPort]
"""
A port in a switch. This demonstrates a lot advanced functionality in the ROC-GUI.
First it is a double keyed list, with cage-number being a reference to switch-model-port
(by leafref) but qualified further by the chosen switch port (using must rule with a
predicate)
The second key is a number, but is restricted by the cage-number chosen and the switch model
through a must rule. The number cannot exceed the max-channels of the corresponding
switch-model-port.
The speed is restricted through a leafref, but then more specifically restricted using a must
rule - it must be one of the leaf-list values in the corresponding switch-model-port.
Because it is a mandadory field, it must be specified at the same time as the port is being
created. The GUI needs to retrieve the valid set of speed options before the port exists.
This is done through the API which is driven by the leaf-selection extension, and the
leaf-selection-default value (used temporarily during the initial probe of what the valid
options should be) (list)
"""
