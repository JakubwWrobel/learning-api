from typing import Optional, List
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status, Query
import auth
import models

router = APIRouter(prefix="/items", tags=["Items"])


@router.post("/", response_model=models.ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    item: models.ItemCreate,
    current_user: models.UserResponse = Depends(auth.get_current_user)
):
    new_item = models.ItemResponse(
        id=auth.item_id_counter,
        title=item.title,
        description=item.description,
        owner_id=current_user.id,
        created_at=datetime.utcnow()
    )
    auth.items_db[auth.item_id_counter] = new_item
    auth.item_id_counter += 1
    return new_item


@router.get("/", response_model=List[models.ItemResponse])
def get_items(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(10, ge=1, le=100, description="Maximum items to return"),
    search: Optional[str] = Query(None, description="Search in title and description"),
    current_user: models.UserResponse = Depends(auth.get_current_user)
):
    user_items = [item for item in auth.items_db.values() if item.owner_id == current_user.id]
    
    if search:
        search_lower = search.lower()
        user_items = [
            item for item in user_items
            if search_lower in item.title.lower() or 
            (item.description and search_lower in item.description.lower())
        ]
    
    user_items.sort(key=lambda x: x.created_at, reverse=True)
    
    return user_items[skip:skip + limit]


@router.get("/{item_id}", response_model=models.ItemResponse)
def get_item(
    item_id: int,
    current_user: models.UserResponse = Depends(auth.get_current_user)
):
    item = auth.items_db.get(item_id)
    if not item or item.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return item


@router.put("/{item_id}", response_model=models.ItemResponse)
def update_item(
    item_id: int,
    item_update: models.ItemUpdate,
    current_user: models.UserResponse = Depends(auth.get_current_user)
):
    item = auth.items_db.get(item_id)
    if not item or item.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    update_data = item_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)
    
    auth.items_db[item_id] = item
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(
    item_id: int,
    current_user: models.UserResponse = Depends(auth.get_current_user)
):
    item = auth.items_db.get(item_id)
    if not item or item.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    del auth.items_db[item_id]
