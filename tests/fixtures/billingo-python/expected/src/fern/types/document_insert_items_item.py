

import typing

from .document_item_data import DocumentItemData
from .document_product_data import DocumentProductData

DocumentInsertItemsItem = typing.Union[DocumentItemData, DocumentProductData]
