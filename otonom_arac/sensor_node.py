import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class SensorNode(Node):
    def __init__(self):
        super().__init__('sensor_node')
        # İki ayrı topic, iki ayrı publisher
        self.hiz_pub = self.create_publisher(Float64, 'arac_hizi', 10)
        self.mesafe_pub = self.create_publisher(Float64, 'engel_mesafesi', 10)
        # Saniyede bir yeni değer üret
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        hiz = Float64()
        hiz.data = round(random.uniform(30.0, 80.0), 1)       # km/sa

        mesafe = Float64()
        mesafe.data = round(random.uniform(1.0, 40.0), 1)     # metre

        self.hiz_pub.publish(hiz)
        self.mesafe_pub.publish(mesafe)
        self.get_logger().info(f'Hız: {hiz.data} km/sa | Engel: {mesafe.data} m')


def main(args=None):
    rclpy.init(args=args)
    node = SensorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
