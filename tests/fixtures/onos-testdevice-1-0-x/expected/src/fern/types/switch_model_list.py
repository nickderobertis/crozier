

import typing

from .switch_model import SwitchModel

SwitchModelList = typing.List[SwitchModel]
"""
A model of switch - here the switch models are like a library of preconfigured switch.
They are referred to by the 'switch' instances, and give a template of ports and port speeds
that may be used when configuring switches.
Here we give it a description and a display-name, and also a map of attributes that
may be used to arbitarilily assign values at runtime (list)
"""
