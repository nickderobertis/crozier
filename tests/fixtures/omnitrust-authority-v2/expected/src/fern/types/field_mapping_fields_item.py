

import typing

from .extended_key_usage_mapped_field import ExtendedKeyUsageMappedField
from .extension_mapped_field import ExtensionMappedField
from .key_usage_mapped_field import KeyUsageMappedField
from .rdn_mapped_field import RdnMappedField
from .san_mapped_field import SanMappedField

FieldMappingFieldsItem = typing.Union[
    ExtendedKeyUsageMappedField, ExtensionMappedField, KeyUsageMappedField, RdnMappedField, SanMappedField
]
