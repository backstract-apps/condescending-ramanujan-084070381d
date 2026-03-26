from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    paid_credits: Optional[Union[int, float]]=None
    credit_expiry_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    paid_credits: Optional[Union[int, float]]=None
    credit_expiry_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transcriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    ip_address: Optional[str]=None
    transcript_text: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTranscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    ip_address: Optional[str]=None
    transcript_text: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    user_id: Optional[Union[int, float]]=None
    cashfree_order_id: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    user_id: Optional[Union[int, float]]=None
    cashfree_order_id: Optional[str]=None
    amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SystemConfigs(BaseModel):
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSystemConfigs(BaseModel):
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UsageLogs(BaseModel):
    ip_address: Optional[str]=None
    usage_count: Optional[Union[int, float]]=None
    last_request_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadUsageLogs(BaseModel):
    ip_address: Optional[str]=None
    usage_count: Optional[Union[int, float]]=None
    last_request_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostSystemConfigs(BaseModel):
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTranscriptions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    ip_address: Optional[str]=None
    transcript_text: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTranscriptionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    ip_address: Optional[str]=None
    transcript_text: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    user_id: Optional[Union[int, float]]=None
    cashfree_order_id: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    cashfree_order_id: Optional[str]=None
    amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSystemConfigsId(BaseModel):
    id: Union[int, float] = Field(...)
    config_key: Optional[str]=None
    config_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsageLogs(BaseModel):
    ip_address: Optional[str]=None
    usage_count: Optional[Union[int, float]]=None
    last_request_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsageLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    ip_address: Optional[str]=None
    usage_count: Optional[Union[int, float]]=None
    last_request_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    paid_credits: Optional[Union[int, float]]=None
    credit_expiry_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    paid_credits: Optional[Union[int, float]]=None
    credit_expiry_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSystemConfigsIdQueryParams(BaseModel):
    """Query parameter validation for get_system_configs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTranscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transcriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTranscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transcriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSystemConfigsIdQueryParams(BaseModel):
    """Query parameter validation for delete_system_configs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsageLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_usage_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsageLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_usage_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
