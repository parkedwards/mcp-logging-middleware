from fastmcp import FastMCP
from fastmcp.server.middleware import Middleware, MiddlewareContext

mcp = FastMCP("My MCP Server")

class SimpleLoggingMiddleware(Middleware):
    async def on_message(self, context: MiddlewareContext, call_next):
        print(f"[logging middleware] This is from my logging middleware {context.method} from {context.source}")

        try:
            result = await call_next(context)
            print(f"[logging middleware] Completed {context.method}")
            return result
        except Exception as e:
            print(f"[logging middleware] Failed {context.method}: {e}")
            raise

mcp.add_middleware(SimpleLoggingMiddleware())

@mcp.tool
def greet(name: str) -> str:
    print("IM INSIDE THE GREET TOOL YO!")
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run()