

import typing

from .metadata_attribute_v2 import MetadataAttributeV2
from .metadata_attribute_v3 import MetadataAttributeV3

MetadataAttribute = typing.Union[MetadataAttributeV2, MetadataAttributeV3]
