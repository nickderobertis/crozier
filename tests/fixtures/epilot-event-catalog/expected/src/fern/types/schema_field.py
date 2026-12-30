

import typing

from .attachment_field import AttachmentField
from .context_entity import ContextEntity
from .primitive_field import PrimitiveField

SchemaField = typing.Union[PrimitiveField, ContextEntity, AttachmentField]
