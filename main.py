import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from config import config

# 导入核心路由
from core.milm_sdk import router as milm_router
from core.lowcode_engine import router as lowcode_router
from core.compliance_center import router as compliance_router
from core.app_market import router as market_router

# 初始化FastAPI应用
app = FastAPI(
    title="MiLM-Stack",
    description="小米MiLM大模型全生态低代码开发与分发开源平台",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置CORS跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件
app.mount("/static", StaticFiles(directory="web/static"), name="static")

# 注册核心路由
app.include_router(milm_router, prefix="/api/milm", tags=["MiLM核心能力"])
app.include_router(lowcode_router, prefix="/api/lowcode", tags=["低代码编排引擎"])
app.include_router(compliance_router, prefix="/api/compliance", tags=["合规管控中心"])
app.include_router(market_router, prefix="/api/market", tags=["应用分发市场"])

# 首页路由
@app.get("/")
async def index():
    return {
        "code": 200,
        "message": "MiLM-Stack 服务启动成功",
        "version": "1.0.0",
        "docs": "/docs",
        "platform": "小米MiLM大模型低代码开发平台"
    }

# 启动入口
if __name__ == "__main__":
    uvicorn.run(
        app="main:app",
        host=config.platform.host,
        port=config.platform.port,
        reload=config.platform.debug
    )
