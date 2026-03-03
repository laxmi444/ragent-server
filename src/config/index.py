import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# ---------- REQUIRED ENV CHECKS ----------

required_vars = [
    "SUPABASE_API_URL",
    "SUPABASE_SECRET_KEY",
    "CLERK_SECRET_KEY",
    "DOMAIN",
    "S3_BUCKET_NAME",
    "AWS_REGION",
    "AWS_SECRET_ACCESS_KEY",
    "AWS_ACCESS_KEY_ID",
    "REDIS_URL",
    "GROQ_API_KEY",
    "SCRAPINGBEE_API_KEY",
    "TAVILY_API_KEY",
    "OPENAI_API_KEY",   # ✅ ADD THIS
]

missing = [var for var in required_vars if not os.getenv(var)]

if missing:
    raise ValueError(f"Missing environment variables: {', '.join(missing)}")

# ---------- CONFIG DICTIONARY ----------

appConfig = {
    "supabase_api_url": os.getenv("SUPABASE_API_URL"),
    "supabase_secret_key": os.getenv("SUPABASE_SECRET_KEY"),
    "clerk_secret_key": os.getenv("CLERK_SECRET_KEY"),
    "domain": os.getenv("DOMAIN"),
    "s3_bucket_name": os.getenv("S3_BUCKET_NAME"),
    "aws_region": os.getenv("AWS_REGION"),
    "aws_secret_access_key": os.getenv("AWS_SECRET_ACCESS_KEY"),
    "aws_access_key_id": os.getenv("AWS_ACCESS_KEY_ID"),
    "redis_url": os.getenv("REDIS_URL"),
    "groq_api_key": os.getenv("GROQ_API_KEY"),
    "scrapingbee_api_key": os.getenv("SCRAPINGBEE_API_KEY"),
    "tavily_api_key": os.getenv("TAVILY_API_KEY"),
    "openai_api_key": os.getenv("OPENAI_API_KEY"),  # ✅ ADD THIS
}
