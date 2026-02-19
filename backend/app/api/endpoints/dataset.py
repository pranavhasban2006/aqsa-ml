from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List, Dict, Any
from app.services.dataset_service import DatasetService
from app.core.sensitivity_analyzer import SensitivityAnalyzer

router = APIRouter()

# In-memory storage for prototype (NOT for production)
dataset_service = DatasetService()
sensitivity_analyzer = SensitivityAnalyzer()

@router.post("/upload")
async def upload_dataset(file: UploadFile = File(...)):
    if not file.filename.endswith(('.csv', '.xlsx')):
        raise HTTPException(status_code=400, detail="Invalid file format")
    
    content = await file.read()
    result = dataset_service.load_dataset(content, file.filename)
    
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
        
    return result

@router.get("/schema")
def get_schema():
    if dataset_service.df is None:
        raise HTTPException(status_code=404, detail="No dataset loaded")
    return dataset_service.get_schema()

@router.post("/optimize")
def run_optimization(privacy_config: Dict[str, Any]):
    result = dataset_service.run_optimization(privacy_config)
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
    return result

@router.get("/download")
def download_results():
    try:
        zip_buffer = dataset_service.generate_download_package()
        from fastapi.responses import StreamingResponse
        
        return StreamingResponse(
            zip_buffer,
            media_type="application/zip",
            headers={"Content-Disposition": "attachment; filename=anonymized_dataset.zip"}
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
