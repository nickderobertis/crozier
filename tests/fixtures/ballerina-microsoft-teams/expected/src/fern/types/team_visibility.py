

import typing

from .team_visibility_type import TeamVisibilityType

TeamVisibility = typing.Union[TeamVisibilityType, typing.Optional[typing.Dict[str, typing.Any]]]
