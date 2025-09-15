from mcp.server.fastmcp import FastMCP

# Import capability modules
from carla_mcp.capabilities.scene_management import tools as scene_tools
from carla_mcp.capabilities.control_simulation import tools as sim_tools
from carla_mcp.capabilities.data_resources import tools as data_resources_tools
from carla_mcp.capabilities.scene_generation import tools as scene_generation_tools
from carla_mcp.capabilities.sensors_perception import tools as sensors_perception_tools
from carla_mcp.core.logger import get_logger
logger = get_logger("main")
mcp = FastMCP("Carla_MCP", host="0.0.0.0")

# Register capabilities
sim_tools.register(mcp)
scene_tools.register(mcp)
scene_generation_tools.register(mcp)
data_resources_tools.register(mcp)
sensors_perception_tools.register(mcp)

def server():
    """
    Start the Carla_MCP server.
    """
    logger.info("Starting Carla_MCP server...")
    # mcp.run(transport="streamable-http")
    mcp.run(transport="stdio")

