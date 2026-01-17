import os
import asyncio
from supabase import create_client, Client

# Manually load env for this script if needed, or rely on system env
# For now, we will try to read the .env.local file to get creds directly since we are in a script
def get_env_vars():
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend', '.env.local')
    vars = {}
    try:
        with open(env_path, 'r') as f:
            for line in f:
                if '=' in line:
                    key, value = line.strip().split('=', 1)
                    vars[key] = value
    except Exception as e:
        print(f"Error reading .env.local: {e}")
    return vars

async def check_db():
    env = get_env_vars()
    url = env.get("NEXT_PUBLIC_SUPABASE_URL")
    key = env.get("NEXT_PUBLIC_SUPABASE_ANON_KEY")
    
    if not url or not key:
        print("❌ Credentials not found in frontend/.env.local")
        return

    print(f"Connecting to: {url}")
    try:
        supabase: Client = create_client(url, key)
        
        # Try to select from schools
        print("Checking 'schools' table...")
        try:
            response = supabase.table("schools").select("*").limit(1).execute()
            print("✅ 'schools' table exists.")
        except Exception as e:
            print(f"❌ Error accessing 'schools' table: {e}")
            print("   (This usually means the table does not exist. Please run the SQL script.)")

        # Try to select from profiles
        print("Checking 'profiles' table...")
        try:
            response = supabase.table("profiles").select("*").limit(1).execute()
            print("✅ 'profiles' table exists.")
        except Exception as e:
            print(f"❌ Error accessing 'profiles' table: {e}")

    except Exception as e:
        print(f"❌ Connection failed: {e}")

if __name__ == "__main__":
    asyncio.run(check_db())
