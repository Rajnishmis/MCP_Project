from fastapi import FastAPI, Request
import uvicorn
from fastmcp import FastMCP
from mcp_server.models import User
from mcp_server.storage import save_user, read_all_users

# Create MCP + FastAPI app
mcp = FastMCP("local-registration-mcp")
app = FastAPI()

# --- Define normal Python functions ---
def register_user_func(name: str, email: str, dob: str) -> str:
    user = User(name=name, email=email, dob=dob)
    save_user(user.name, user.email, user.dob)
    return f"✅ User {user.name} registered successfully."

def get_all_users_func() -> list:
    users = read_all_users()
    return users

# --- Register these as MCP tools ---
mcp.tool()(register_user_func)
mcp.tool()(get_all_users_func)

# --- HTTP endpoints for Streamlit UI ---
@app.post("/tools/register_user/run")
async def register_user_http(request: Request):
    try:
        data = await request.json()
        print("📩 Incoming data:", data)
        result = register_user_func(**data)
        print("✅ Registration result:", result)
        return {"result": result}
    except Exception as e:
        print("❌ Error:", str(e))
        return {"error": str(e)}

@app.post("/tools/get_all_users/run")
async def get_users_http():
    try:
        result = get_all_users_func()
        return {"data": result}
    except Exception as e:
        print("❌ Error:", str(e))
        return {"error": str(e)}

if __name__ == "__main__":
    print("🚀 MCP HTTP bridge running at http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
