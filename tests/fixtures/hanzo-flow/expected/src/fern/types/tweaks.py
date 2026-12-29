

import typing

from .tweaks_value import TweaksValue

Tweaks = typing.Dict[str, TweaksValue]
"""
A dictionary of tweaks to adjust the flow's execution. Allows customizing flow behavior dynamically. All tweaks are overridden by the input values.
"""
