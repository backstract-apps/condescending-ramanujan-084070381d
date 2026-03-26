from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_system_configs(request: Request, db: Session):

    query = db.query(models.SystemConfigs)

    system_configs_all = query.all()
    system_configs_all = (
        [new_data.to_dict() for new_data in system_configs_all]
        if system_configs_all
        else system_configs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_all": system_configs_all},
    }
    return res


async def get_system_configs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.SystemConfigs)
    query = query.filter(and_(models.SystemConfigs.id == id))

    system_configs_one = query.first()

    system_configs_one = (
        (
            system_configs_one.to_dict()
            if hasattr(system_configs_one, "to_dict")
            else vars(system_configs_one)
        )
        if system_configs_one
        else system_configs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_one": system_configs_one},
    }
    return res


async def post_system_configs(
    request: Request,
    db: Session,
    raw_data: schemas.PostSystemConfigs,
):
    config_key: str = raw_data.config_key
    config_value: str = raw_data.config_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "config_key": config_key,
        "config_value": config_value,
        "created_at_dt": created_at_dt,
    }
    new_system_configs = models.SystemConfigs(**record_to_be_added)
    db.add(new_system_configs)
    db.commit()
    # db.refresh(new_system_configs)
    system_configs_inserted_record = new_system_configs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_inserted_record": system_configs_inserted_record},
    }
    return res


async def get_transcriptions(request: Request, db: Session):

    query = db.query(models.Transcriptions)

    transcriptions_all = query.all()
    transcriptions_all = (
        [new_data.to_dict() for new_data in transcriptions_all]
        if transcriptions_all
        else transcriptions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_all": transcriptions_all},
    }
    return res


async def get_transcriptions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Transcriptions)
    query = query.filter(and_(models.Transcriptions.id == id))

    transcriptions_one = query.first()

    transcriptions_one = (
        (
            transcriptions_one.to_dict()
            if hasattr(transcriptions_one, "to_dict")
            else vars(transcriptions_one)
        )
        if transcriptions_one
        else transcriptions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_one": transcriptions_one},
    }
    return res


async def post_transcriptions(
    request: Request,
    db: Session,
    raw_data: schemas.PostTranscriptions,
):
    user_id: Union[int, float] = raw_data.user_id
    ip_address: str = raw_data.ip_address
    transcript_text: str = raw_data.transcript_text
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "ip_address": ip_address,
        "created_at_dt": created_at_dt,
        "transcript_text": transcript_text,
    }
    new_transcriptions = models.Transcriptions(**record_to_be_added)
    db.add(new_transcriptions)
    db.commit()
    # db.refresh(new_transcriptions)
    transcriptions_inserted_record = new_transcriptions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_inserted_record": transcriptions_inserted_record},
    }
    return res


async def put_transcriptions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTranscriptionsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    ip_address: str = raw_data.ip_address
    transcript_text: str = raw_data.transcript_text
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Transcriptions)
    query = query.filter(and_(models.Transcriptions.id == id))
    transcriptions_edited_record = query.first()

    if transcriptions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "user_id": user_id,
            "ip_address": ip_address,
            "created_at_dt": created_at_dt,
            "transcript_text": transcript_text,
        }.items():
            setattr(transcriptions_edited_record, key, value)

        db.commit()

        # db.refresh(transcriptions_edited_record)

        transcriptions_edited_record = (
            transcriptions_edited_record.to_dict()
            if hasattr(transcriptions_edited_record, "to_dict")
            else vars(transcriptions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_edited_record": transcriptions_edited_record},
    }
    return res


async def delete_transcriptions_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.Transcriptions)
    query = query.filter(and_(models.Transcriptions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transcriptions_deleted = record_to_delete.to_dict()
    else:
        transcriptions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transcriptions_deleted": transcriptions_deleted},
    }
    return res


async def get_payments(request: Request, db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(
    request: Request,
    db: Session,
    raw_data: schemas.PostPayments,
):
    user_id: Union[int, float] = raw_data.user_id
    cashfree_order_id: str = raw_data.cashfree_order_id
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
        "cashfree_order_id": cashfree_order_id,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    # db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPaymentsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    cashfree_order_id: str = raw_data.cashfree_order_id
    amount: float = raw_data.amount
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
            "cashfree_order_id": cashfree_order_id,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()

        # db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def put_system_configs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutSystemConfigsId,
):
    id: Union[int, float] = raw_data.id
    config_key: str = raw_data.config_key
    config_value: str = raw_data.config_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SystemConfigs)
    query = query.filter(and_(models.SystemConfigs.id == id))
    system_configs_edited_record = query.first()

    if system_configs_edited_record:
        for key, value in {
            "id": id,
            "config_key": config_key,
            "config_value": config_value,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(system_configs_edited_record, key, value)

        db.commit()

        # db.refresh(system_configs_edited_record)

        system_configs_edited_record = (
            system_configs_edited_record.to_dict()
            if hasattr(system_configs_edited_record, "to_dict")
            else vars(system_configs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_edited_record": system_configs_edited_record},
    }
    return res


async def delete_system_configs_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.SystemConfigs)
    query = query.filter(and_(models.SystemConfigs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        system_configs_deleted = record_to_delete.to_dict()
    else:
        system_configs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"system_configs_deleted": system_configs_deleted},
    }
    return res


async def get_usage_logs(request: Request, db: Session):

    query = db.query(models.UsageLogs)

    usage_logs_all = query.all()
    usage_logs_all = (
        [new_data.to_dict() for new_data in usage_logs_all]
        if usage_logs_all
        else usage_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"usage_logs_all": usage_logs_all},
    }
    return res


async def get_usage_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UsageLogs)
    query = query.filter(and_(models.UsageLogs.id == id))

    usage_logs_one = query.first()

    usage_logs_one = (
        (
            usage_logs_one.to_dict()
            if hasattr(usage_logs_one, "to_dict")
            else vars(usage_logs_one)
        )
        if usage_logs_one
        else usage_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"usage_logs_one": usage_logs_one},
    }
    return res


async def post_usage_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsageLogs,
):
    ip_address: str = raw_data.ip_address
    usage_count: Union[int, float] = raw_data.usage_count
    last_request_dt: str = convert_to_datetime(raw_data.last_request_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "ip_address": ip_address,
        "usage_count": usage_count,
        "created_at_dt": created_at_dt,
        "last_request_dt": last_request_dt,
    }
    new_usage_logs = models.UsageLogs(**record_to_be_added)
    db.add(new_usage_logs)
    db.commit()
    # db.refresh(new_usage_logs)
    usage_logs_inserted_record = new_usage_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"usage_logs_inserted_record": usage_logs_inserted_record},
    }
    return res


async def put_usage_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsageLogsId,
):
    id: Union[int, float] = raw_data.id
    ip_address: str = raw_data.ip_address
    usage_count: Union[int, float] = raw_data.usage_count
    last_request_dt: str = convert_to_datetime(raw_data.last_request_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UsageLogs)
    query = query.filter(and_(models.UsageLogs.id == id))
    usage_logs_edited_record = query.first()

    if usage_logs_edited_record:
        for key, value in {
            "id": id,
            "ip_address": ip_address,
            "usage_count": usage_count,
            "created_at_dt": created_at_dt,
            "last_request_dt": last_request_dt,
        }.items():
            setattr(usage_logs_edited_record, key, value)

        db.commit()

        # db.refresh(usage_logs_edited_record)

        usage_logs_edited_record = (
            usage_logs_edited_record.to_dict()
            if hasattr(usage_logs_edited_record, "to_dict")
            else vars(usage_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"usage_logs_edited_record": usage_logs_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    paid_credits: Union[int, float] = raw_data.paid_credits
    credit_expiry_dt: str = convert_to_datetime(raw_data.credit_expiry_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "paid_credits": paid_credits,
        "created_at_dt": created_at_dt,
        "credit_expiry_dt": credit_expiry_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    paid_credits: Union[int, float] = raw_data.paid_credits
    credit_expiry_dt: str = convert_to_datetime(raw_data.credit_expiry_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "paid_credits": paid_credits,
            "created_at_dt": created_at_dt,
            "credit_expiry_dt": credit_expiry_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_usage_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.UsageLogs)
    query = query.filter(and_(models.UsageLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        usage_logs_deleted = record_to_delete.to_dict()
    else:
        usage_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"usage_logs_deleted": usage_logs_deleted},
    }
    return res
