

import typing

from .permission import Permission

DirPermissions = typing.Dict[str, typing.List[Permission]]
"""
hash map with directory as key and an array of permissions as value. Directories must be absolute paths, permissions for root directory ("/") are required
"""
