from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from database import supabase
from auth import get_current_user

router = APIRouter(  # initialize the api router
    tags=["projects"]  # give tag of projects
)

# if the user enters incorrect info here, the error message sent back to the frontend is taken care of by the pydantic model.
class ProjectCreate(BaseModel):
    name: str
    description: str = ""


@router.get("/api/projects")
def get_projects(clerk_id: str = Depends(get_current_user)):  # only query the rows that belong to the particular user
    try:
        # eq = filtering the projects for this particular clerk id
        result = supabase.table('projects').select("*").eq('clerk_id', clerk_id).execute()

        return {  # return the data to the frontend
            "message": "Projects retrieved sucessfully",
            "data": result.data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get projects: {str(e)}")


# when user creates a project
@router.post("/api/projects")
def create_project(project: ProjectCreate, clerk_id: str = Depends(get_current_user)):
    try:
        # insert new project into the databse
        project_result = supabase.table("projects").insert({  # creating new project row
            "name": project.name,
            "description": project.description.capitalize(),  # FIX: call capitalize()
            "clerk_id": clerk_id
        }).execute()  # FIX: call execute()

        if not project_result.data:
            # if the data is not present
            raise HTTPException(status_code=500, detail="Failed to create project")

        created_project = project_result.data[0]  # created project
        project_id = created_project["id"]  # project id

        # create default settings for the project
        settings_result = supabase.table("project_settings").insert({
            "project_id": project_id,
            "embedding_model": "BAAI/bge-large-en-v1.5",
            "rag_strategy": "basic",
            "agent_type": "agentic",
            "chunks_per_search": 10,
            "final_context_size": 5,
            "similarity_threshold": 0.3,
            "number_of_queries": 5,
            "reranking_enabled": True,
            "reranking_model": "rerank-english-v3.0",
            "vector_weight": 0.7,
            "keyword_weight": 0.3
        }).execute()

        if not settings_result.data:
            # if settings creation fails, we should clean up the project
            supabase.table("projects").delete().eq("id", project_id).execute()
            raise HTTPException(status_code=500, detail="Failed to create project setttings")

        return {
            "message": "Project created successfully",
            "data": created_project
        }

    except Exception as e:
        # 500 = server error
        raise HTTPException(status_code=500, detail=f"Failed to create project: {str(e)}")


@router.delete("/api/projects/{project_id}")  # the server will get the project id which one to delete
def delete_project(
    project_id: str,
    clerk_id: str = Depends(get_current_user)
):
    try:
        # verify project exists and belongs to the user
        project_result = supabase.table("projects") \
            .select("*") \
            .eq("id", project_id) \
            .eq("clerk_id", clerk_id) \
            .execute()

        if not project_result.data:
            # 404 = somethings wrong with the client
            raise HTTPException(status_code=404, detail="Project not found or access denied")

        # delete project (CASCADE handles all related data like the project_settings and project_documents)
        deleted_result = supabase.table("projects") \
            .delete() \
            .eq("id", project_id) \
            .eq("clerk_id", clerk_id) \
            .execute()

        if not deleted_result.data:
            raise HTTPException(status_code=500, detail="Failed to delete the project")

        return {
            "message": "Project deleted successfully",
            "data": deleted_result.data
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete project: {str(e)}")
