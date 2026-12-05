

import typing

from .object_definition import ObjectDefinition
from .string_definition import StringDefinition

TemplateHttpForward = typing.Union[StringDefinition, ObjectDefinition]
