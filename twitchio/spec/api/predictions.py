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
    "CreatePredictionResponse",
    "CreatePredictionResponseData",
    "CreatePredictionResponseDataOutcomes",
    "CreatePredictionResponseDataOutcomesTopPredictors",
    "EndPredictionResponse",
    "EndPredictionResponseData",
    "EndPredictionResponseDataOutcomes",
    "EndPredictionResponseDataOutcomesTopPredictors",
    "GetPredictionsResponse",
    "GetPredictionsResponseData",
    "GetPredictionsResponseDataOutcomes",
    "GetPredictionsResponseDataOutcomesTopPredictors",
    "GetPredictionsResponsePagination",
)


class GetPredictionsResponseDataOutcomesTopPredictors(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str
    channel_points_used: int
    channel_points_won: int


class GetPredictionsResponseDataOutcomes(msgspec.Struct, kw_only=True):
    id: str
    title: str
    users: int
    channel_points: int
    top_predictors: list[GetPredictionsResponseDataOutcomesTopPredictors] | None
    color: str


class GetPredictionsResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    winning_outcome_id: str | None
    outcomes: list[GetPredictionsResponseDataOutcomes]
    prediction_window: int
    status: str
    created_at: str
    ended_at: str | None
    locked_at: str | None


class GetPredictionsResponsePagination(msgspec.Struct, kw_only=True):
    cursor: str | None = None


class GetPredictionsResponse(msgspec.Struct, kw_only=True):
    data: list[GetPredictionsResponseData]
    pagination: GetPredictionsResponsePagination


class CreatePredictionResponseDataOutcomesTopPredictors(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str
    channel_points_used: int
    channel_points_won: int


class CreatePredictionResponseDataOutcomes(msgspec.Struct, kw_only=True):
    id: str
    title: str
    users: int
    channel_points: int
    top_predictors: list[CreatePredictionResponseDataOutcomesTopPredictors] | None
    color: str


class CreatePredictionResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    winning_outcome_id: str | None
    outcomes: list[CreatePredictionResponseDataOutcomes]
    prediction_window: int
    status: str
    created_at: str
    ended_at: str | None
    locked_at: str | None


class CreatePredictionResponse(msgspec.Struct, kw_only=True):
    data: list[CreatePredictionResponseData]


class EndPredictionResponseDataOutcomesTopPredictors(msgspec.Struct, kw_only=True):
    user_id: str
    user_name: str
    user_login: str
    channel_points_used: int
    channel_points_won: int


class EndPredictionResponseDataOutcomes(msgspec.Struct, kw_only=True):
    id: str
    title: str
    users: int
    channel_points: int
    top_predictors: list[EndPredictionResponseDataOutcomesTopPredictors] | None
    color: str


class EndPredictionResponseData(msgspec.Struct, kw_only=True):
    id: str
    broadcaster_id: str
    broadcaster_name: str
    broadcaster_login: str
    title: str
    winning_outcome_id: str | None
    outcomes: list[EndPredictionResponseDataOutcomes]
    prediction_window: int
    status: str
    created_at: str
    ended_at: str | None
    locked_at: str | None


class EndPredictionResponse(msgspec.Struct, kw_only=True):
    data: list[EndPredictionResponseData]
