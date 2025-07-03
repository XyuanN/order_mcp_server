from mcp.server.fastmcp import FastMCP
from orders.fast import OrderFlowFast

# mcp = FastMCP("get_order_state_by_apitest", port=8002, host="qa-agent.intra.didichuxing.com")
mcp = FastMCP("get_order_state_by_apitest")


@mcp.tool()
def driver_take_order(phone):
    variables = OrderFlowFast().create_order(phone)
    result = OrderFlowFast().accept_order(variables)
    return result

@mcp.tool()
def driver_arrive(phone):
    variables = OrderFlowFast().create_order(phone)
    result = OrderFlowFast().driver_arrived(variables)
    return result

@mcp.tool()
def begin_order(phone):
    variables = OrderFlowFast().create_order(phone)
    result = OrderFlowFast().start_trip(variables)
    return result

@mcp.tool()
def end_order(phone):
    variables = OrderFlowFast().create_order(phone)
    result = OrderFlowFast().complete_order(variables)
    return result

if __name__ == "__main__":
    print("Starting MCP server...")
    # mcp.run(transport = 'sse')
    mcp.run(transport = 'stdio')