
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from auth import get_current_organiser
from dependencies import get_db
from models.organiser import OrganiserProfile
from schemas.organiser import (
    OrganiserProfileCreate,
    OrganiserProfileResponse,
)


router = APIRouter(
    prefix="/organisers",
    tags=["Organisers"]
)


# CREATE ORGANISER BUSINESS PROFILE

@router.post(
    "/profile",
    response_model=OrganiserProfileResponse,
    status_code=status.HTTP_201_CREATED
)
def create_organiser_profile(
    profile_data: OrganiserProfileCreate,
    current_user=Depends(get_current_organiser),
    db: Session = Depends(get_db)
):

    # Check whether the organiser already has a profile
    existing_profile = db.query(OrganiserProfile).filter(
        OrganiserProfile.user_id == current_user.id
    ).first()

    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Organiser profile already exists"
        )

    # Create a new organiser profile
    new_profile = OrganiserProfile(
        user_id=current_user.id,
        business_name=profile_data.business_name,
        description=profile_data.description,
        contact_number=profile_data.contact_number,
        business_location=profile_data.business_location,
        years_of_experience=profile_data.years_of_experience
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile


# VIEW OWN ORGANISER PROFILE

@router.get(
    "/profile/me",
    response_model=OrganiserProfileResponse,
    status_code=status.HTTP_200_OK
)
def get_my_organiser_profile(
    current_user=Depends(get_current_organiser),
    db: Session = Depends(get_db)
):

    profile = db.query(OrganiserProfile).filter(
        OrganiserProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organiser profile not found"
        )

    return profile
@router.put(
    "/profile",
    response_model=OrganiserProfileResponse,
    status_code=status.HTTP_200_OK
)
def update_organiser_profile(
    profile_data: OrganiserProfileCreate,
    current_user=Depends(get_current_organiser),
    db: Session = Depends(get_db)
):
    profile = db.query(OrganiserProfile).filter(
        OrganiserProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organiser profile not found"
        )

    profile.business_name = profile_data.business_name
    profile.description = profile_data.description
    profile.contact_number = profile_data.contact_number
    profile.business_location = profile_data.business_location
    profile.years_of_experience = profile_data.years_of_experience

    db.commit()
    db.refresh(profile)

    return profile
@router.get(
    "/",
    response_model=list[OrganiserProfileResponse],
    status_code=status.HTTP_200_OK
)
def get_all_organisers(
    db: Session = Depends(get_db)
):
    organisers = db.query(OrganiserProfile).filter(
        OrganiserProfile.is_verified == True
    ).all()

    return organisers
@router.get(
    "/{organiser_id}",
    response_model=OrganiserProfileResponse,
    status_code=status.HTTP_200_OK
)
def get_organiser_by_id(
    organiser_id: int,
    db: Session = Depends(get_db)
):
    organiser = db.query(OrganiserProfile).filter(
        OrganiserProfile.id == organiser_id,
        OrganiserProfile.is_verified == True
    ).first()

    if not organiser:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Organiser not found"
        )

    return organiser
