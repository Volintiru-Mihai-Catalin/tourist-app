from typing import List

from fastapi import (
    APIRouter,
    status,
    HTTPException
)

from app.schemas.attractions import (
    AttractionRead,
    AttractionCreate
)


LOCAL_REGISTRY = {}


router = APIRouter(
    prefix='/attractions'
)


@router.get('/', response_model=list[AttractionRead], status_code=status.HTTP_200_OK)
def get_attractions():
    return list(LOCAL_REGISTRY.values())
    


@router.post('/', status_code=status.HTTP_201_CREATED)
def post_attraction(attraction: AttractionCreate):
    LOCAL_REGISTRY[len(LOCAL_REGISTRY)] = {'id': len(LOCAL_REGISTRY), **attraction.model_dump()}
    return {'message': 'Created'}


@router.delete('/{attraction_id}', status_code=status.HTTP_200_OK)
def delete_attraction(attraction_id: int):
    try:
        LOCAL_REGISTRY.pop(attraction_id)
    except KeyError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Attraction not found'
        )

    return {'message': 'Deleted'}