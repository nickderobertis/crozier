

import typing

from .context_entity import ContextEntity
from .primitive_field import PrimitiveField

CustomSchemaField = typing.Union[PrimitiveField, ContextEntity]
