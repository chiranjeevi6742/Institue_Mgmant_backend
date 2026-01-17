import os
from supabase import create_client, Client

# These should be loaded from environment variables
# Ensure you run the backend with these variables set
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")

if not url or not key:
    print("Warning: SUPABASE_URL or SUPABASE_KEY not set.")
    supabase = None
else:
    supabase: Client = create_client(url, key)
