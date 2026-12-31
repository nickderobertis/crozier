

LiveEventStream = str
"""
UTF-8 Server-Sent Events stream. `changed` event data is JSON with one `changed` array. Allowed resource keys are auctions, banking, bidders, bonds, central-bank, operations, and registry. Comment frames are connection/heartbeat signals. No domain data is sent.
"""
