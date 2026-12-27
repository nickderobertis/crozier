

from __future__ import annotations

import typing

from .boolean_attribute_content_v2 import BooleanAttributeContentV2
from .code_block_attribute_content_v2 import CodeBlockAttributeContentV2
from .date_attribute_content_v2 import DateAttributeContentV2
from .date_time_attribute_content_v2 import DateTimeAttributeContentV2
from .file_attribute_content_v2 import FileAttributeContentV2
from .float_attribute_content_v2 import FloatAttributeContentV2
from .integer_attribute_content_v2 import IntegerAttributeContentV2
from .object_attribute_content_v2 import ObjectAttributeContentV2
from .secret_attribute_content_v2 import SecretAttributeContentV2
from .string_attribute_content_v2 import StringAttributeContentV2
from .text_attribute_content_v2 import TextAttributeContentV2
from .time_attribute_content_v2 import TimeAttributeContentV2

if typing.TYPE_CHECKING:
    from .credential_attribute_content_v2 import CredentialAttributeContentV2
BaseAttributeContentDtoV2 = typing.Union[
    BooleanAttributeContentV2,
    CodeBlockAttributeContentV2,
    "CredentialAttributeContentV2",
    DateAttributeContentV2,
    DateTimeAttributeContentV2,
    FileAttributeContentV2,
    FloatAttributeContentV2,
    IntegerAttributeContentV2,
    ObjectAttributeContentV2,
    SecretAttributeContentV2,
    StringAttributeContentV2,
    TextAttributeContentV2,
    TimeAttributeContentV2,
]
