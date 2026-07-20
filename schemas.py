from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    capsule_id: Optional[Union[int, float]]=None
    entry_time_dt: Any
    duration_hours: int
    total_cost: float
    status: str
    qr_code_data: Optional[str]=None
    otp_code: Optional[str]=None
    otp_expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    capsule_id: Optional[Union[int, float]]=None
    entry_time_dt: Any
    duration_hours: int
    total_cost: float
    status: str
    qr_code_data: Optional[str]=None
    otp_code: Optional[str]=None
    otp_expires_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Capsules(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float
    price_per_hour: float
    max_stay_hours: int
    amenities: Optional[str]=None
    safety_score: Optional[Union[int, float]]=None
    cleaning_status: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    photos: Optional[str]=None
    operator_contact: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadCapsules(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float
    price_per_hour: float
    max_stay_hours: int
    amenities: Optional[str]=None
    safety_score: Optional[Union[int, float]]=None
    cleaning_status: Optional[str]=None
    is_available: Optional[Union[int, float]]=None
    photos: Optional[str]=None
    operator_contact: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    mobile_number: str
    emergency_contact: str
    govt_id_type: Optional[str]=None
    govt_id_url: Optional[str]=None
    selfie_url: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    mobile_number: str
    emergency_contact: str
    govt_id_type: Optional[str]=None
    govt_id_url: Optional[str]=None
    selfie_url: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    capsule_id: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    rating: int
    review_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    capsule_id: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    rating: int
    review_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostReviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    capsule_id: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    review_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    capsule_id: Optional[Union[int, float]]=None
    booking_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    review_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostCapsules(BaseModel):
    name: str = Field(..., max_length=255)
    address: str = Field(..., max_length=100)
    latitude: Any = Field(...)
    longitude: Any = Field(...)
    price_per_hour: Any = Field(...)
    max_stay_hours: int = Field(...)
    amenities: Optional[str]=None
    safety_score: Optional[int]=None
    cleaning_status: Optional[str]=None
    is_available: Optional[int]=None
    photos: Optional[str]=None
    operator_contact: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCapsulesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    address: str = Field(..., max_length=100)
    latitude: Any = Field(...)
    longitude: Any = Field(...)
    price_per_hour: Any = Field(...)
    max_stay_hours: int = Field(...)
    amenities: Optional[str]=None
    safety_score: Optional[int]=None
    cleaning_status: Optional[str]=None
    is_available: Optional[int]=None
    photos: Optional[str]=None
    operator_contact: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[int]=None
    capsule_id: Optional[int]=None
    entry_time_dt: str = Field(..., max_length=100)
    duration_hours: int = Field(...)
    total_cost: Any = Field(...)
    status: str = Field(..., max_length=50)
    qr_code_data: Optional[str]=None
    otp_code: Optional[str]=None
    otp_expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    capsule_id: Optional[int]=None
    entry_time_dt: str = Field(..., max_length=100)
    duration_hours: int = Field(...)
    total_cost: Any = Field(...)
    status: str = Field(..., max_length=50)
    qr_code_data: Optional[str]=None
    otp_code: Optional[str]=None
    otp_expires_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    full_name: str = Field(..., max_length=255)
    mobile_number: str = Field(..., max_length=20)
    emergency_contact: str = Field(..., max_length=20)
    govt_id_type: Optional[str]=None
    govt_id_url: Optional[str]=None
    selfie_url: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    full_name: str = Field(..., max_length=255)
    mobile_number: str = Field(..., max_length=20)
    emergency_contact: str = Field(..., max_length=20)
    govt_id_type: Optional[str]=None
    govt_id_url: Optional[str]=None
    selfie_url: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCapsulesIdQueryParams(BaseModel):
    """Query parameter validation for get_capsules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCapsulesIdQueryParams(BaseModel):
    """Query parameter validation for delete_capsules_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookingsIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_id"""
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


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
