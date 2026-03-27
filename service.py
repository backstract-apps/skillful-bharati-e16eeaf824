from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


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


async def get_activities(request: Request, db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def get_activities_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def post_activities(
    request: Request,
    db: Session,
    raw_data: schemas.PostActivities,
):
    day_id: Union[int, float] = raw_data.day_id
    title: str = raw_data.title
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    category: str = raw_data.category
    location_name: str = raw_data.location_name

    record_to_be_added = {
        "title": title,
        "day_id": day_id,
        "category": category,
        "location_name": location_name,
        "start_time_dt": start_time_dt,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    # db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutActivitiesId,
):
    id: Union[int, float] = raw_data.id
    day_id: Union[int, float] = raw_data.day_id
    title: str = raw_data.title
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    category: str = raw_data.category
    location_name: str = raw_data.location_name

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "day_id": day_id,
            "category": category,
            "location_name": location_name,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()

        # db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def delete_activities_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def get_collaborators(request: Request, db: Session):

    query = db.query(models.Collaborators)

    collaborators_all = query.all()
    collaborators_all = (
        [new_data.to_dict() for new_data in collaborators_all]
        if collaborators_all
        else collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_all": collaborators_all},
    }
    return res


async def get_collaborators_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.id == id))

    collaborators_one = query.first()

    collaborators_one = (
        (
            collaborators_one.to_dict()
            if hasattr(collaborators_one, "to_dict")
            else vars(collaborators_one)
        )
        if collaborators_one
        else collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_one": collaborators_one},
    }
    return res


async def post_collaborators(
    request: Request,
    db: Session,
    raw_data: schemas.PostCollaborators,
):
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "trip_id": trip_id,
        "user_id": user_id,
        "created_at_dt": created_at_dt,
    }
    new_collaborators = models.Collaborators(**record_to_be_added)
    db.add(new_collaborators)
    db.commit()
    # db.refresh(new_collaborators)
    collaborators_inserted_record = new_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_inserted_record": collaborators_inserted_record},
    }
    return res


async def put_collaborators_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCollaboratorsId,
):
    id: Union[int, float] = raw_data.id
    trip_id: Union[int, float] = raw_data.trip_id
    user_id: Union[int, float] = raw_data.user_id
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.id == id))
    collaborators_edited_record = query.first()

    if collaborators_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "trip_id": trip_id,
            "user_id": user_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(collaborators_edited_record, key, value)

        db.commit()

        # db.refresh(collaborators_edited_record)

        collaborators_edited_record = (
            collaborators_edited_record.to_dict()
            if hasattr(collaborators_edited_record, "to_dict")
            else vars(collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_edited_record": collaborators_edited_record},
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
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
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
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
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


async def delete_collaborators_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Collaborators)
    query = query.filter(and_(models.Collaborators.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        collaborators_deleted = record_to_delete.to_dict()
    else:
        collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"collaborators_deleted": collaborators_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """x9aVuHUE3nmEfgtWm987u459IqCZ2hiA0ctYLcK2QgI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_days(request: Request, db: Session):

    query = db.query(models.Days)

    days_all = query.all()
    days_all = [new_data.to_dict() for new_data in days_all] if days_all else days_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"days_all": days_all},
    }
    return res


async def get_days_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Days)
    query = query.filter(and_(models.Days.id == id))

    days_one = query.first()

    days_one = (
        (days_one.to_dict() if hasattr(days_one, "to_dict") else vars(days_one))
        if days_one
        else days_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"days_one": days_one},
    }
    return res


async def post_days(
    request: Request,
    db: Session,
    raw_data: schemas.PostDays,
):
    trip_id: Union[int, float] = raw_data.trip_id
    date_dt: str = convert_to_datetime(raw_data.date_dt)
    day_number: Union[int, float] = raw_data.day_number
    location_label: str = raw_data.location_label

    record_to_be_added = {
        "date_dt": date_dt,
        "trip_id": trip_id,
        "day_number": day_number,
        "location_label": location_label,
    }
    new_days = models.Days(**record_to_be_added)
    db.add(new_days)
    db.commit()
    # db.refresh(new_days)
    days_inserted_record = new_days.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"days_inserted_record": days_inserted_record},
    }
    return res


async def put_days_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutDaysId,
):
    id: Union[int, float] = raw_data.id
    trip_id: Union[int, float] = raw_data.trip_id
    date_dt: str = convert_to_datetime(raw_data.date_dt)
    day_number: Union[int, float] = raw_data.day_number
    location_label: str = raw_data.location_label

    query = db.query(models.Days)
    query = query.filter(and_(models.Days.id == id))
    days_edited_record = query.first()

    if days_edited_record:
        for key, value in {
            "id": id,
            "date_dt": date_dt,
            "trip_id": trip_id,
            "day_number": day_number,
            "location_label": location_label,
        }.items():
            setattr(days_edited_record, key, value)

        db.commit()

        # db.refresh(days_edited_record)

        days_edited_record = (
            days_edited_record.to_dict()
            if hasattr(days_edited_record, "to_dict")
            else vars(days_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"days_edited_record": days_edited_record},
    }
    return res


async def delete_days_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Days)
    query = query.filter(and_(models.Days.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        days_deleted = record_to_delete.to_dict()
    else:
        days_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"days_deleted": days_deleted},
    }
    return res


async def get_trips(request: Request, db: Session):

    query = db.query(models.Trips)

    trips_all = query.all()
    trips_all = (
        [new_data.to_dict() for new_data in trips_all] if trips_all else trips_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_all": trips_all},
    }
    return res


async def get_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    trips_one = query.first()

    trips_one = (
        (trips_one.to_dict() if hasattr(trips_one, "to_dict") else vars(trips_one))
        if trips_one
        else trips_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_one": trips_one},
    }
    return res


async def post_trips(
    request: Request,
    db: Session,
    raw_data: schemas.PostTrips,
):
    owner_id: Union[int, float] = raw_data.owner_id
    title: str = raw_data.title
    destination: str = raw_data.destination
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "owner_id": owner_id,
        "destination": destination,
        "created_at_dt": created_at_dt,
        "start_date_dt": start_date_dt,
    }
    new_trips = models.Trips(**record_to_be_added)
    db.add(new_trips)
    db.commit()
    # db.refresh(new_trips)
    trips_inserted_record = new_trips.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_inserted_record": trips_inserted_record},
    }
    return res


async def put_trips_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTripsId,
):
    id: Union[int, float] = raw_data.id
    owner_id: Union[int, float] = raw_data.owner_id
    title: str = raw_data.title
    destination: str = raw_data.destination
    start_date_dt: str = convert_to_datetime(raw_data.start_date_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))
    trips_edited_record = query.first()

    if trips_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "owner_id": owner_id,
            "destination": destination,
            "created_at_dt": created_at_dt,
            "start_date_dt": start_date_dt,
        }.items():
            setattr(trips_edited_record, key, value)

        db.commit()

        # db.refresh(trips_edited_record)

        trips_edited_record = (
            trips_edited_record.to_dict()
            if hasattr(trips_edited_record, "to_dict")
            else vars(trips_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_edited_record": trips_edited_record},
    }
    return res


async def delete_trips_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Trips)
    query = query.filter(and_(models.Trips.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        trips_deleted = record_to_delete.to_dict()
    else:
        trips_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"trips_deleted": trips_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    record_to_be_added = {
        "id": id,
        "email": user_identity,
        "password": encrypt_pass,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """x9aVuHUE3nmEfgtWm987u459IqCZ2hiA0ctYLcK2QgI="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJyYWh1bGthdGhheWF0MDAwQGdtYWlsLmNvbSIsICJ1c2VyX2lkIjogImU5OGJmZmVhMDlhZDQxOTliYTA3NzcyYjIxMWE3MDAzIiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMDEiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIlJhaHVsS2F0aGF5YXQiLCAic2lnbnVwX3F1ZXN0aW9uIjogMywgInRva2VuX2xpbWl0IjogbnVsbCwgInRva2VuX3R5cGUiOiAiYWNjZXNzIiwgImV4cCI6IDE3NzUyMzg1MzYsICJleHBpcnlfdGltZSI6IDE3NzUyMzg1MzZ9FofFr9wR8cArLIvEtk7vCnWS-CoJidu9Sw1PYH4iedV1tBF6XHzW_AWfZ1jhr0UMrUrZQmDvk3AxFMNuu_CICQ",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://api-release.beemerbenzbentley.site/sigma/api/v1/sso/auth/google/login?collection_id=coll_3a82ee1c8ebc4943b95bfaf30c707a84",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
