import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class JancsiPublisher(Node):
    def __init__(self):
        super().__init__('jancsi_publisher')
        self.publisher_ = self.create_publisher(String, 'jancsi_topic', 10)
        timer_period = 1.0  # másodpercenként
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = f'Jancsi-robot él: {self.i}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Üzenet küldve: "{msg.data}"')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    node = JancsiPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
