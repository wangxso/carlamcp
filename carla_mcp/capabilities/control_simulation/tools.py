from mcp.server.fastmcp import FastMCP
import carla
from carla_mcp.core.carla_manager import get_world, get_client
from carla_mcp.core.logger import get_logger
import random
logger = get_logger("control_simulation")

def register(mcp: FastMCP):
    @mcp.tool(title="Apply Control Commands", description="Apply a list of control commands to the vehicle")
    def apply_control_commands(commands_list: list) -> str:
        """Apply control commands to the vehicle"""
        client = get_client()
        client.apply_batch(commands_list)
        logger.info(f"Applied {len(commands_list)} control commands")

        return f"Applied {len(commands_list)} control commands"

    @mcp.tool(title="Spawn Actor", description="Spawn an actor in the simulation")
    def spawn_actor(bp_id='vehicle.audi.a2', x=0, y=0, z=0, pitch=0, yaw=0, roll=0):
        world = get_world()
        bp = world.get_blueprint_library().find(bp_id)
        transform = carla.Transform(carla.Location(x=x, y=y, z=z), carla.Rotation(pitch=pitch, yaw=yaw, roll=roll))
        if bp:
            actor = world.spawn_actor(bp, transform)
            logger.info(f"Spawned actor: {actor.id}")
            return f"Spawned actor: {actor.id}"
        logger.error(f"Blueprint not found: {bp_id}")
        return f"Blueprint not found: {bp_id}"

    @mcp.tool(title="Set Autopilot", description="Set the autopilot state of a vehicle")
    def set_autopilot(actor_id: int, enabled: bool) -> str:
        """Set the autopilot state of a vehicle"""
        world = get_world()
        actor = world.get_actor(actor_id)
        if actor and 'vehicle' in actor.type_id:
            actor.set_autopilot(enabled)
            state = "Enabled" if enabled else "Disabled"
            logger.info(f"{state} autopilot for vehicle {actor.id}")
            return f"{state} autopilot for vehicle {actor.id}"
        logger.error(f"Vehicle not found: {actor_id}")
        return f"Vehicle not found: {actor_id}"

    @mcp.tool(title="spectator with ego", description="Enable spectator mode with ego vehicle")
    def spectator_with_ego(ego_id: int) -> dict:
        """Enable or disable spectator mode with ego vehicle"""
        world = get_world()
        ego_actor = world.get_actor(ego_id)
        spectator = world.get_spectator()
        transform = ego_actor.get_transform()
        spectator.set_transform(carla.Transform(transform.location + carla.Location(z=20),
                                                            carla.Rotation(pitch=-90)))
        spectator.set_target(ego_actor)
        return {"message": f"Enabled spectator mode with ego vehicle {ego_id}"}
    @mcp.tool(name="set_traffic_light_state")
    def set_traffic_light_state(light_id, state='green', duration=10.0):
        """设置交通信号灯状态"""
        world = get_world()
        light = world.get_actor(light_id)
        
        if light and 'traffic_light' in light.type_id:
            if state == 'green':
                light.set_state(carla.TrafficLightState.Green)
            elif state == 'yellow':
                light.set_state(carla.TrafficLightState.Yellow)
            elif state == 'red':
                light.set_state(carla.TrafficLightState.Red)
                
            light.set_green_time(duration if state == 'green' else 0.0)
            light.set_yellow_time(duration if state == 'yellow' else 0.0)
            light.set_red_time(duration if state == 'red' else 0.0)
            
            return f"Set traffic light {light_id} to {state} for {duration}s"
        return f"Traffic light not found: {light_id}"
    @mcp.tool(name="spawn_pedestrian")
    def spawn_pedestrian(x=None, y=None, z=None, speed=1.0):
        """生成行人"""
        world = get_world()
        walker_bp = random.choice(world.get_blueprint_library().filter('*pedestrian*'))
        
        # 如果没有指定位置，则使用随机可行走位置
        if x is None or y is None or z is None:
            spawn_point = random.choice(world.get_map().get_spawn_points())
            transform = carla.Transform(spawn_point.location, spawn_point.rotation)
        else:
            transform = carla.Transform(carla.Location(x=x, y=y, z=z))
        
        # 尝试生成行人，最多重试3次
        for attempt in range(3):
            try:
                walker = world.spawn_actor(walker_bp, transform)
                break
            except RuntimeError as e:
                if "collision" in str(e) and attempt < 2:
                    # 轻微调整位置
                    transform.location.x += random.uniform(-1.0, 1.0)
                    transform.location.y += random.uniform(-1.0, 1.0)
                    continue
                raise
        
        controller_bp = world.get_blueprint_library().find('controller.ai.walker')
        controller = world.spawn_actor(controller_bp, carla.Transform(), walker)
        controller.start()
        controller.go_to_location(world.get_random_location_from_navigation())
        controller.set_max_speed(speed)
        
        return {"walker_id": walker.id, "controller_id": controller.id}
    
    @mcp.tool(name="follow_actor")
    def follow_actor(actor_id: int) -> str:
        """视角移动到actor的位置"""
        world = get_world()
        actor = world.get_actor(actor_id)
        spectator = world.get_spectator()
        transform = actor.get_transform()
        spectator.set_transform(carla.Transform(transform.location + carla.Location(z=20),
                                                            carla.Rotation(pitch=-90)))
        spectator.set_target(actor)
        return {"message": f"Enabled spectator mode with ego vehicle {actor_id}"}
       

       