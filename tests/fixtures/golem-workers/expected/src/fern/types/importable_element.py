

import typing

from .importable_element_one_value import ImportableElementOneValue

ImportableElement = typing.Union[str, typing.Dict[str, ImportableElementOneValue]]
