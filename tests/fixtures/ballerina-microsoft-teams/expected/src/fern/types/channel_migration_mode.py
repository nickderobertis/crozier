

import typing

from .migration_mode import MigrationMode

ChannelMigrationMode = typing.Union[MigrationMode, typing.Optional[typing.Dict[str, typing.Any]]]
