from fastapi import Request,Response
from fastapi.responses import JSONResponse

async def error_handler(request:Request,exc:Exception):
    return JSONResponse(status_code=500,content={"message":str(exc)})

async def custom_error_handler(request:Request,exc:Exception):
    return JSONResponse(status_code=500,content={"message":str(exc)})