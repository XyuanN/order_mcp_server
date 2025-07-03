# 🌟 Order MCP Server
Order MCP Server 是一个实现线上环境快车订单流转的 MCP Server，通过导入 sdk，你能够实现端到端的司机接单，司机到达，开始计费，结束订单的 UI 自动化。

## 🚀 快速开始

1. **克隆仓库** 

    ```bash 
    git clone git@git.xiaojukeji.com:dmq/order_mcp_server.git
    ```

2. **安装依赖s**

    ```bash
    pip install uv
    uv venv
    source .venv/bin/activate
    uv add "mcp[cli]"
    pip install -r requirements.txt
    ```

2. **两种启动方式**

    ```bash
    # sse运行
    mcp = FastMCP("get_order_state_by_apitest", port=8002, host="域名/ip")
    mcp.run(transport = 'sse')

    # stdio本地运行
    mcp = FastMCP("get_order_state_by_apitest")
    mcp.run(transport = 'stdio')
    ```

## 🧐 即将上线
后续 Order MCP Server 会新增专车、豪车等不同车型的订单流转功能。