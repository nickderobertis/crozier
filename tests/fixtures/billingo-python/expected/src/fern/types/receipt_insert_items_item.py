

import typing

from .receipt_item_data import ReceiptItemData
from .receipt_product_data import ReceiptProductData

ReceiptInsertItemsItem = typing.Union[ReceiptItemData, ReceiptProductData]
