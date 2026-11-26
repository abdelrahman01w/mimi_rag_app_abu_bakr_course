from fastapi import FastAPI , APIRouter , Depends , UploadFile,status
from fastapi.responses import JSONResponse
import os
import aiofiles
from helpers.config import get_settings,Settings
from controllers import DataController,ProjectController # we can use it if we put `import` in `__init__.py`
from models import ResponseSignal
import logging

logger = logging.getLogger("uvicorn.error")

data_router= APIRouter(
    prefix="/api/v1/data", # put prefix before any routes
    tags=["api_v1","data"]
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id:str ,file:UploadFile # UploadFile : used for treatment with files
                     ,app_settings: Settings= Depends(get_settings)):
    
    #validate File Properties 
    pass
    data_conteroller=DataController() 
    is_valid,result_signal = data_conteroller.validate_uploaded_file(file=file)

    if not is_valid:
        return JSONResponse(
            status_code= status.HTTP_400_BAD_REQUEST,
            content= {
                "signal":result_signal
            }
        )
    project_dir_path = ProjectController().get_project_path(project_id=project_id)
    file_path,file_id = data_conteroller.generate_unique_filepath(
        original_file_name= file.filename,
        project_id=project_id
    )
    try:
        async with aiofiles.open(file_path,'wb') as f:
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE): # read chunk by chunk
                await f.write(chunk)
    except Exception as e:
        logger.error(f" Error while uploading file {e}")
        
        return JSONResponse(
            status_code= status.HTTP_400_BAD_REQUEST,
            content= {
                "signal":ResponseSignal.FILE_UPLOADED_FAILED.value
                }
            )
    return JSONResponse(
                content= {
                    "signal":ResponseSignal.FILE_UPLOADED_SECCESS.value,
                    'file_id': file_id
                }
            )