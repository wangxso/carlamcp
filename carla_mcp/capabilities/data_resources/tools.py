from mcp.server.fastmcp import FastMCP
import carla
from carla_mcp.core.carla_manager import get_world, get_client
def register(mcp: FastMCP):
    @mcp.tool(name="list_actors", description="List all actors in the simulation")
    def list_actors():
        world = get_world()
        actors = world.get_actors()
        return [(actor.id) for actor in actors]

    @mcp.tool(name="list_vehicle_blueprints", description="List all vehicle blueprints")
    def list_vehicle_blueprints():
        world = get_world()
        blueprints = world.get_blueprint_library().filter('vehicle.*')
        return [bp.id for bp in blueprints]

    @mcp.tool(name="list_maps", description="List all available maps")
    def list_maps():
        client = get_client()
        maps = client.get_available_maps()
        return maps

    @mcp.tool(name="list_sensor_blueprints", description="List all sensor blueprints available in CARLA")
    def list_sensor_blueprints():
        world = get_world()
        blueprints = world.get_blueprint_library().filter('sensor.*')
        return [bp.id for bp in blueprints]
    @mcp.tool(name="get_actor_details", description="Get details of a specific actor by ID")
    def get_actor_details(actor_id: int):
        world = get_world()
        actor = world.get_actor(actor_id)
        if actor:
            return {
                "id": actor.id,
                "type": actor.type_id,
                "transform": {
                    "location": {
                        "x": actor.get_location().x,
                        "y": actor.get_location().y,
                        "z": actor.get_location().z
                    },
                    "rotation": {
                        "pitch": actor.get_rotation().pitch,
                        "yaw": actor.get_rotation().yaw,
                        "roll": actor.get_rotation().roll
                    }
                }
            }
        return {"error": "Actor not found"}
    @mcp.tool(name="get_world_settings", description="Get current world settings")
    def get_world_settings():
        world = get_world()
        settings = world.get_settings()
        return {
            "fps": settings.fixed_delta_seconds,
            "sync_mode": settings.synchronous_mode,
            "no_rendering_mode": settings.no_rendering_mode,
            "substepping": settings.substepping,
            "max_substep_delta_time": settings.max_substep_delta_time,
            "max_substeps": settings.max_substeps,
        }

