import rclpy
from rclpy.node import Node

class HelloJancsi(Node):
    def __init__(self):
        super().__init__('hello_jancsi')
        self.get_logger().info('Hello Jancsi! Működik a ROS 2!')

def main(args=None):
    rclpy.init(args=args)
    node = HelloJancsi()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
