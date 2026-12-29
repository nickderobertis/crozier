

import typing

from .group_id_required_error import GroupIdRequiredError
from .null_characters_forbidden_error import NullCharactersForbiddenError

BadRequestErrorBody = typing.Union[NullCharactersForbiddenError, GroupIdRequiredError]
