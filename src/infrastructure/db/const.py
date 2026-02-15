from datetime import datetime
from typing import Annotated

from sqlalchemy import String, DateTime, Text, JSON
from sqlalchemy.orm import mapped_column

int_pk = Annotated[int, mapped_column(primary_key=True)]

str_16 = Annotated[str, mapped_column(String(16), nullable=False)]
str_32 = Annotated[str, mapped_column(String(32), nullable=False)]
str_64 = Annotated[str, mapped_column(String(64), nullable=False)]
str_128 = Annotated[str, mapped_column(String(128), nullable=False)]
str_256 = Annotated[str, mapped_column(String(256), nullable=False)]
str_512 = Annotated[str, mapped_column(String(512), nullable=False)]
str_1024 = Annotated[str, mapped_column(String(1024), nullable=False)]

text = Annotated[str, mapped_column(Text)]

bool_false = Annotated[bool, mapped_column(default=False)]
bool_true = Annotated[bool, mapped_column(default=True)]

datetime_tz = Annotated[datetime, mapped_column(DateTime(timezone=True))]

json = Annotated[JSON, mapped_column(JSON)]
