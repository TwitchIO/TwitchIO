"""MIT License

Copyright (c) 2025 - Present Evie. P., Chillymosh and TwitchIO

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

import msgspec


__all__ = (
    "CreateConduitsResponse",
    "CreateConduitsResponseData",
    "DeleteConduitResponse",
    "GetConduitShardsResponse",
    "GetConduitShardsResponseData",
    "GetConduitShardsResponseDataTransport",
    "GetConduitShardsResponsePagination",
    "GetConduitsResponse",
    "GetConduitsResponseData",
    "UpdateConduitShardsResponse",
    "UpdateConduitShardsResponseData",
    "UpdateConduitShardsResponseDataTransport",
    "UpdateConduitShardsResponseErrors",
    "UpdateConduitsResponse",
    "UpdateConduitsResponseData",
)


class GetConduitsResponseData(msgspec.Struct, kw_only=True):
    id: str
    shard_count: int


class GetConduitsResponse(msgspec.Struct, kw_only=True):
    data: list[GetConduitsResponseData]


class CreateConduitsResponseData(msgspec.Struct, kw_only=True):
    id: str
    shard_count: int


class CreateConduitsResponse(msgspec.Struct, kw_only=True):
    data: list[CreateConduitsResponseData]


class UpdateConduitsResponseData(msgspec.Struct, kw_only=True):
    id: str
    shard_count: int


class UpdateConduitsResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateConduitsResponseData]


class DeleteConduitResponse(msgspec.Struct, kw_only=True):
    pass


class GetConduitShardsResponseDataTransport(msgspec.Struct, kw_only=True):
    method: str
    callback: str | None = None
    session_id: str | None = None
    connected_at: str | None = None
    disconnected_at: str | None = None


class GetConduitShardsResponseData(msgspec.Struct, kw_only=True):
    id: str
    status: str
    transport: GetConduitShardsResponseDataTransport


class GetConduitShardsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetConduitShardsResponse(msgspec.Struct, kw_only=True):
    data: list[GetConduitShardsResponseData]
    pagination: GetConduitShardsResponsePagination


class UpdateConduitShardsResponseDataTransport(msgspec.Struct, kw_only=True):
    method: str
    callback: str | None = None
    session_id: str | None = None
    connected_at: str | None = None
    disconnected_at: str | None = None


class UpdateConduitShardsResponseData(msgspec.Struct, kw_only=True):
    id: str
    status: str
    transport: UpdateConduitShardsResponseDataTransport


class UpdateConduitShardsResponseErrors(msgspec.Struct, kw_only=True):
    id: str
    message: str
    code: str


class UpdateConduitShardsResponse(msgspec.Struct, kw_only=True):
    data: list[UpdateConduitShardsResponseData]
    errors: list[UpdateConduitShardsResponseErrors]
