import os
from dotenv import load_dotenv
from pydantic import BaseModel

# 加载环境变量
load_dotenv()

class MiLMConfig(BaseModel):
    """小米MiLM大模型专属配置"""
    api_base: str = os.getenv("MILM_API_BASE", "https://api.xiaomi.com/llm/v1")
    api_key: str = os.getenv("MILM_API_KEY", "")
    default_model: str = os.getenv("MILM_DEFAULT_MODEL", "MiLM-V2.5-Pro")
    embedding_model: str = "MiLM-Embedding"
    multimodal_model: str = "MiLM-V2.5-Vision"
    # 长上下文专属优化参数
    long_context_enhance: bool = True
    max_context_token: int = 1000000
    tool_call_precision: str = "high"

class SafeConfig(BaseModel):
    """小米内容安全审核配置（合规管控核心）"""
    api_base: str = os.getenv("MILM_SAFE_API_BASE", "https://api.xiaomi.com/safe/v1")
    api_key: str = os.getenv("MILM_SAFE_API_KEY", "")
    safe_check_enable: bool = True
    audit_log_enable: bool = True

class PlatformConfig(BaseModel):
    """平台全局配置（2亿额度管控核心）"""
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    secret_key: str = os.getenv("PLATFORM_SECRET_KEY", "mil_stack_default_key")
    # 额度管控配置
    single_user_daily_quota: int = 1000000  # 单用户日额度上限
    total_monthly_quota: int = 200000000  # 平台月度总额度（2亿，精准匹配申请）
    quota_warning_threshold: float = 0.8  # 额度预警阈值
    # 开发者配置
    max_developer_count: int = 10000  # 平台最大支持开发者数量
    app_market_enable: bool = True

class GlobalConfig:
    milm: MiLMConfig = MiLMConfig()
    safe: SafeConfig = SafeConfig()
    platform: PlatformConfig = PlatformConfig()

config = GlobalConfig()
