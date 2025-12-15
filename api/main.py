from fastapi import FastAPI, APIRouter, HTTPException
from bson.objectid import ObjectId
from .database import get_db
from .schemas import Student
from .config import Config

app = FastAPI()
router = APIRouter()

def all_tasks(cursor):
    tasks = []
    for task in cursor:
        # Convert ObjectId to string for JSON serialization
        if '_id' in task:
            task['_id'] = str(task['_id'])
        tasks.append(task)
    return tasks

# Read
@router.get("/get")
async def get_all_data():
    db = get_db()
    collection = db.students  # Assuming your collection is named 'students'
    data = collection.find()
    return all_tasks(data)

    #Create
@router.post("/")
async def create_data(student: Student):
    try:
        db = get_db()
        collection = db.students
        student_data = student.dict()
        result = collection.insert_one(student_data)
        student_data["_id"] = str(result.inserted_id)
        return {"status_code": 200, "message": "success", "data": student_data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    #update
@router.put("/{id}")
async def update_data(id: str, student: Student):
    try:
        db = get_db()
        collection = db.students
        obj_id = ObjectId(id)
        
        # Check if document exists
        if not collection.find_one({"_id": obj_id}):
            raise HTTPException(status_code=404, detail="Student not found")
            
        # Update the document
        update_data = student.dict(exclude_unset=True)
        result = collection.update_one(
            {"_id": obj_id},
            {"$set": update_data}
        )
        
        if result.modified_count == 1:
            return {"status_code": 200, "message": "success updated", "data": student.dict()}
        else:
            raise HTTPException(status_code=500, detail="Failed to update student")
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    #delete
@router.delete("/{id}")
async def delete_data(id: str):
    try:
        db = get_db()
        collection = db.students
        obj_id = ObjectId(id)
        
        # Check if document exists
        if not collection.find_one({"_id": obj_id}):
            raise HTTPException(status_code=404, detail="Student not found")
            
        # Delete the document
        result = collection.delete_one({"_id": obj_id})
        
        if result.deleted_count == 1:
            return {"status_code": 200, "message": "success deleted", "data": id}
        else:
            raise HTTPException(status_code=500, detail="Failed to delete student")
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
    
app.include_router(router)