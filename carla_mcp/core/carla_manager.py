from typing import Optional
import carla

# 全局 client / world
client: Optional[carla.Client] = None
carla_world: Optional[carla.World] = None

def connect(host: str = "127.0.0.1", port: int = 2000, timeout: float = 10.0):
    """
    Connect to the CARLA Simulator and update the global world
    """
    global client, carla_world
    client = carla.Client(host, port)
    client.set_timeout(timeout)
    carla_world = client.get_world()
    return client, carla_world

def get_client() -> carla.Client:
    if client is None:
        raise RuntimeError("CARLA client is not initialized, please call connect() first")
    return client

def get_world() -> carla.World:
    if carla_world is None:
        raise RuntimeError("CARLA world is not initialized, please call connect() first")
    return carla_world
