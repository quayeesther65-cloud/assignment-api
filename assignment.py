from fastapi import APIRouter, HTTPException
router = APIRouter()
from pydantic import BaseModel,Field
from datetime import date

#This is what an assignment looks like when we send it to the student
class Assignment(BaseModel):
 id: int
title: str = Field(min_length= 3, max_length= 100)
due_date: date
done: bool = False

 # This is what the student will send to us when they create a new assignment 
class AssignmentCreate(BaseModel):
 title: str = Field(min_length= 3, max_length= 100)
 due_date: date
 done: bool = False

 # Our in-memory database of assignments
assignments = []
next_id = 1

 # This is the endpoint to create a new assignment
@router.post("/assignments")
def create_assignment(assignment: AssignmentCreate):
    global next_id
    new_assignment = Assignment(id=next_id, **assignment.dict())
    assignments.append(new_assignment)
    next_id = next_id + 1
    return new_assignment


 #Read get all assignments
@router.get("/assignments")
def get_assignments():
    return assignments

#Read get assignment by id
@router.get("/assignments/{assignment_id}")
def get_assignment(assignment_id: int):
    for assignment in assignments:
     if assignment.id == assignment_id:
        return assignment
                
    raise HTTPException(status_code=404, detail="Assignment not found")

# Mark the assignment as done or not done
@router.put("/assignments/{assignment_id}")
def update_assignment(assignment_id: int, done: bool):
    for assignment in assignments:
         if assignment.id == assignment_id:
            assignment.done = done
            return assignment
                 
    raise HTTPException(status_code=404, detail="Assignment not found")

# To remove an assignment from the list by its id
@router.delete("/assignments/{assignment_id}")
def delete_assignment(assignment_id: int):
    for assignment in assignments:
          if assignment.id == assignment_id:
             assignments.remove(assignment)
             return {"message": "Assignment deleted successfully"}
                 
    raise HTTPException(status_code=404, detail="Assignment not found")



   





