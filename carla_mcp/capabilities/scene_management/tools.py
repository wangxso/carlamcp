from mcp.server.fastmcp import FastMCP
import carla
from carla_mcp.core.carla_manager import connect, get_client, get_world
from carla_mcp.core.logger import get_logger

logger = get_logger("scene_management")

def register(mcp: FastMCP):
    @mcp.tool(name="connect_to_server")

    def connect_to_server(host: str = "localhost", port: int = 2000, timeout: int = 10) -> str:
        """Connect to the CARLA server and initialize the world"""
        client, world = connect(host, port, timeout)
        logger.info(f"Connected to CARLA {host}:{port}, current map={world.get_map().name}")
        return f"Connected to CARLA {host}:{port}, current map={world.get_map().name}"
    @mcp.tool(name="disconnect_from_server")
    def disconnect_from_server():
        """Disconnect from the CARLA server"""
        client = get_client()
        client = None
        carla_world = None
        logger.info("Disconnected from CARLA server")
        return "Disconnected from server"
    
    @mcp.tool(name="load_map")
    def load_map(map_name: str):
        client = get_client()
        client.load_world(map_name)
        logger.info(f"Loaded map: {map_name}")

        return f"Loaded map: {map_name}"

    @mcp.tool(name="reset_world")
    def reset_world():
        client = get_client()
        world = get_world()
        # 停止并销毁所有controller
        for controller in world.get_actors().filter('*controller*'):
            controller.stop()
        # 销毁所有车辆
        for vehicle in world.get_actors().filter('*vehicle*'):
            vehicle.destroy()
        # 销毁所有行人
        for walker in world.get_actors().filter('*walker*'):
            walker.destroy()
        client.reload_world(reset_settings=True)
        logger.info("Reset world")

        return "Reset world"

    @mcp.tool(name="set_weather")
    def set_weather(weather_preset: str = 'ClearNoon'):
        """设置天气预设"""
        weather_presets = {
            'ClearNoon': carla.WeatherParameters.ClearNoon,
            'CloudyNoon': carla.WeatherParameters.CloudyNoon,
            'WetNoon': carla.WeatherParameters.WetNoon,
            'SoftRainNoon': carla.WeatherParameters.SoftRainNoon
        }
        logger.info(f"Setting weather to {weather_preset}")
        
        if weather_preset in weather_presets:
            world = get_world()
            world.set_weather(weather_presets[weather_preset])
            return f"Set weather to {weather_preset}"
        return f"Invalid weather preset: {weather_preset}"
    
    @mcp.tool(name="set_weather_custom")
    def set_weather_custom(cloudiness: float = 0.0, precipitation: float = 0.0, sun_azimuth_angle: float = 0.0, sun_altitude_angle: float = 0.0, wind_intensity: float = 0.0, fog_density: float = 0.0, fog_distance: float = 0.0,
                            wetness: float = 0.0, fog_falloff: float = 0.0, scattering_intensity: float = 0.0, mie_scattering_scale: float = 0.0, rayleigh_scattering_scale: float = 0.0, dust_storm: float = 0.0):
        """设置自定义天气"""
        """
        cloudiness (float)
        Values range from 0 to 100, being 0 a clear sky and 100 one completely covered with clouds.
        precipitation (float)
        Rain intensity values range from 0 to 100, being 0 none at all and 100 a heavy rain.
        precipitation_deposits (float)
        Determines the creation of puddles. Values range from 0 to 100, being 0 none at all and 100 a road completely capped with water. Puddles are created with static noise, meaning that they will always appear at the same locations.
        wind_intensity (float)
        Controls the strenght of the wind with values from 0, no wind at all, to 100, a strong wind. The wind does affect rain direction and leaves from trees, so this value is restricted to avoid animation issues.
        sun_azimuth_angle (float - degrees)
        The azimuth angle of the sun. Values range from 0 to 360. Zero is an origin point in a sphere determined by Unreal Engine.
        sun_altitude_angle (float - degrees)
        Altitude angle of the sun. Values range from -90 to 90 corresponding to midnight and midday each.
        fog_density (float)
        Fog concentration or thickness. It only affects the RGB camera sensor. Values range from 0 to 100.
        fog_distance (float - meters)
        Fog start distance. Values range from 0 to infinite.
        wetness (float)
        Wetness intensity. It only affects the RGB camera sensor. Values range from 0 to 100.
        fog_falloff (float)
        Density of the fog (as in specific mass) from 0 to infinity. The bigger the value, the more dense and heavy it will be, and the fog will reach smaller heights. Corresponds to Fog Height Falloff in the UE docs.
        If the value is 0, the fog will be lighter than air, and will cover the whole scene.
        A value of 1 is approximately as dense as the air, and reaches normal-sized buildings.
        For values greater than 5, the air will be so dense that it will be compressed on ground level.
        scattering_intensity (float)
        Controls how much the light will contribute to volumetric fog. When set to 0, there is no contribution.
        mie_scattering_scale (float)
        Controls interaction of light with large particles like pollen or air pollution resulting in a hazy sky with halos around the light sources. When set to 0, there is no contribution.
        rayleigh_scattering_scale (float)
        Controls interaction of light with small particles like air molecules. Dependent on light wavelength, resulting in a blue sky in the day or red sky in the evening.
        dust_storm (float)
        Determines the strength of the dust storm weather. Values range from 0 to 100. 0 means no dust storm at all, and 100 a very strong dust storm.
        """
        world = get_world()
        weather = carla.WeatherParameters(
            cloudiness=cloudiness,
            precipitation=precipitation,
            sun_azimuth_angle=sun_azimuth_angle,
            sun_altitude_angle=sun_altitude_angle,
            wind_intensity=wind_intensity,
            fog_density=fog_density,
            fog_distance=fog_distance,
            wetness=wetness,
            fog_falloff=fog_falloff,
            scattering_intensity=scattering_intensity,
            mie_scattering_scale=mie_scattering_scale,
            rayleigh_scattering_scale=rayleigh_scattering_scale,
            dust_storm=dust_storm
        )
        world.set_weather(weather)
        logger.info(f"Set custom weather: {weather}")

        return f"Set custom weather: {weather}"
