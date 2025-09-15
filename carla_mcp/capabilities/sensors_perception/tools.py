from mcp.server.fastmcp import FastMCP
import carla
from carla_mcp.core.carla_manager import get_world, get_client

def register(mcp: FastMCP):
    @mcp.tool(name="add_camera")
    def add_camera(ego_vehicle_id: int, x = 1.5, y = 0.0, z = 0.5, pitch = 0.0, yaw = 0.0, roll = 0.0, im_width = 1280, im_height = 720, fov = 110, sensor_tick = 1.0):
        world = get_world()
        ego_vehicle = world.get_actor(ego_vehicle_id)
        if not ego_vehicle:
            return {"error": "Ego vehicle not found"}
        camera_init_trans = carla.Transform(carla.Location(x=x, y=y, z=z), carla.Rotation(pitch=pitch, yaw=yaw, roll=roll))
        camera_bp = world.get_blueprint_library().find('sensor.camera.rgb')
        if camera_bp:
            camera_bp.set_attribute('image_size_x', f'{im_width}') #图像宽度
            camera_bp.set_attribute('image_size_y', f'{im_height}')#图像高度
            camera_bp.set_attribute('fov', f'{fov}')#水平视长角 （度）
            camera_bp.set_attribute('sensor_tick', f'{sensor_tick}')#消息间隔时间 （s）
        camera_actor = world.spawn_actor(camera_bp, camera_init_trans, attach_to=ego_vehicle)
        return {"id": camera_actor.id, "type": "camera"}
    @mcp.tool(name="add_lidar")
    def add_lidar(vehicle_id, x=1.5, y=0.0, z=2.4, channels=32, range=50, points_per_second=56000):
        """添加激光雷达传感器到车辆"""
        world = get_world()
        vehicle = world.get_actor(vehicle_id)
        
        lidar_bp = world.get_blueprint_library().find('sensor.lidar.ray_cast')
        lidar_bp.set_attribute('channels', str(channels))
        lidar_bp.set_attribute('range', str(range))
        lidar_bp.set_attribute('points_per_second', str(points_per_second))
        
        transform = carla.Transform(carla.Location(x=x, y=y, z=z))
        lidar = world.spawn_actor(lidar_bp, transform, attach_to=vehicle)
        return {"id": lidar.id, "type": "lidar"}