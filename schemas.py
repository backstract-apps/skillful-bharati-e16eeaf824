from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Days(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    date_dt: Optional[Any]=None
    day_number: Optional[Union[int, float]]=None
    location_label: Optional[str]=None


class ReadDays(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    date_dt: Optional[Any]=None
    day_number: Optional[Union[int, float]]=None
    location_label: Optional[str]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    day_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    category: Optional[str]=None
    location_name: Optional[str]=None


class ReadActivities(BaseModel):
    day_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[Any]=None
    category: Optional[str]=None
    location_name: Optional[str]=None
    class Config:
        from_attributes = True


class Collaborators(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCollaborators(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostActivities(BaseModel):
    day_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    category: Optional[str]=None
    location_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Union[int, float] = Field(...)
    day_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    start_time_dt: Optional[str]=None
    category: Optional[str]=None
    location_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostCollaborators(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCollaboratorsId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostDays(BaseModel):
    trip_id: Optional[Union[int, float]]=None
    date_dt: Optional[str]=None
    day_number: Optional[Union[int, float]]=None
    location_label: Optional[str]=None

    class Config:
        from_attributes = True



class PutDaysId(BaseModel):
    id: Union[int, float] = Field(...)
    trip_id: Optional[Union[int, float]]=None
    date_dt: Optional[str]=None
    day_number: Optional[Union[int, float]]=None
    location_label: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTripsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    destination: Optional[str]=None
    start_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCollaboratorsIdQueryParams(BaseModel):
    """Query parameter validation for get_collaborators_id"""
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


class DeleteCollaboratorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_collaborators_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDaysIdQueryParams(BaseModel):
    """Query parameter validation for get_days_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDaysIdQueryParams(BaseModel):
    """Query parameter validation for delete_days_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTripsIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTripsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
