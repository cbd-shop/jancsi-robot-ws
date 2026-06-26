import rclpy
from rclpy.node import Node
from nav_msgs.msg import OccupancyGrid
from geometry_msgs.msg import PoseStamped
import random
import time

class JuliskaAutoExplorer(Node):
    def __init__(self):
        super().__init__('juliska_auto_explorer')
        self.subscription = self.create_subscription(OccupancyGrid, '/map', self.map_callback, 10)
        self.publisher = self.create_publisher(PoseStamped, '/goal_pose', 10)
        self.latest_map = None
        self.last_goal_time = 0
        self.create_timer(2.0, self.timer_callback)
        self.get_logger().info('Juliska Autonom Felfedezo elindult! Keresem a hatarvonalakat...')

    def map_callback(self, msg):
        self.latest_map = msg

    def timer_callback(self):
        if self.latest_map is None:
            return
        
        # 25 másodpercenként küldünk új koordinátát, hogy legyen ideje odagurulni
        now = time.time()
        if now - self.last_goal_time < 25:
            return

        data = self.latest_map.data
        width = self.latest_map.info.width
        height = self.latest_map.info.height
        resolution = self.latest_map.info.resolution
        origin_x = self.latest_map.info.origin.position.x
        origin_y = self.latest_map.info.origin.position.y

        frontiers = []
        
        # Végigpásztázzuk a térképet határvonalakért
        for y in range(1, height - 1):
            for x in range(1, width - 1):
                idx = y * width + x
                # Ha a cella fehér (szabad terület)
                if data[idx] == 0:
                    # Megnézzük a közvetlen szomszédait
                    neighbors = [data[idx + 1], data[idx - 1], data[idx + width], data[idx - width]]
                    # Ha van köztük szürke (ismeretlen -1), akkor ez egy határpont!
                    if -1 in neighbors:
                        frontiers.append((x, y))

        if frontiers:
            # Kiválasztunk egy véletlenszerű ismeretlen határszélt
            target_x, target_y = random.choice(frontiers)
            
            # Pixelből valós méretű világkoordinátát számolunk
            world_x = target_x * resolution + origin_x
            world_y = target_y * resolution + origin_y

            goal = PoseStamped()
            goal.header.frame_id = 'map'
            goal.header.stamp = self.get_clock().now().to_msg()
            goal.pose.position.x = world_x
            goal.pose.position.y = world_y
            goal.pose.orientation.w = 1.0

            self.publisher.publish(goal)
            self.get_logger().info(f'Uj terulet felfedezese! Celpont kivezelve -> X: {world_x:.2f}, Y: {world_y:.2f}')
            self.last_goal_time = now
        else:
            self.get_logger().info('Minden zugot belattam, nincs több felfedezheto terület!')

def main(args=None):
    rclpy.init(args=args)
    node = JuliskaAutoExplorer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
