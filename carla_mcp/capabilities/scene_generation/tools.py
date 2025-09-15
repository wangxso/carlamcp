import random
from mcp.server.fastmcp import FastMCP
import carla
from carla_mcp.core.carla_manager import get_world, get_client
def register(mcp: FastMCP):
    @mcp.tool(name="spawn_vehicle_random",description="Spawn a random vehicle with autopilot")
    def spawn_vehicle_random(bp: str):

        world = get_world()
        client = get_client()
        blueprint = world.get_blueprint_library().find(bp)

        transform = random.choice(world.get_map().get_spawn_points())
        ego_vehicle = world.spawn_actor(blueprint, transform)
        ego_vehicle.set_autopilot(True)
        return {"id": ego_vehicle.id, "type": "vehicle"}
    @mcp.tool(name="spawn_vehiclle_random_follow",description="Spawn a random vehicle with autopilot and spectator mode ")
    def spawn_vehiclle_random_follow(bp: str):
        world = get_world()
        client = get_client()
        blueprint = world.get_blueprint_library().find(bp)
        transform = random.choice(world.get_map().get_spawn_points())
        ego_vehicle = world.spawn_actor(blueprint, transform)
        ego_vehicle.set_autopilot(True)
        spectator = world.get_spectator()
        transform = ego_vehicle.get_transform()
        spectator.set_transform(carla.Transform(transform.location + carla.Location(z=20),
                                                            carla.Rotation(pitch=-90)))
        return {"id": ego_vehicle.id, "type": "vehicle"}